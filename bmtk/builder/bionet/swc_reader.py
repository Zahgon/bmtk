import os
import re
from collections import namedtuple
import numpy as np
import pandas as pd
from neuron import h

from bmtk.simulator.bionet import nrn


SegmentProps = namedtuple('SegmentProps', ['type', 'area', 'x', 'dist', 'length', 'dist0', 'dist1', 'sec_id'])
SegmentCoords = namedtuple('SegmentCoords', ['p0', 'p1', 'p05'])


def rotation_matrix(axis, theta):
    """Return the rotation matrix associated with counterclockwise rotation about the given axis by theta radians.
    """
    axis = np.asarray(axis)
    theta = np.asarray(theta)
    axis = axis/np.sqrt(np.dot(axis, axis))
    a = np.cos(theta/2.0)
    b, c, d = -axis*np.sin(theta/2.0)
    aa, bb, cc, dd = a*a, b*b, c*c, d*d
    bc, ad, ac, ab, bd, cd = b*c, a*d, a*c, a*b, b*d, c*d

    return np.array([
        [aa+bb-cc-dd, 2*(bc+ad), 2*(bd-ac)],
        [2*(bc-ad), aa+cc-bb-dd, 2*(cd+ab)],
        [2*(bd+ac), 2*(cd-ab), aa+dd-bb-cc]
    ])


class SWCReader(object):
    sec_type_swc = {
        'soma': 1, 'somatic': 1,
        'axon': 2, 'axonal': 2,
        'dend': 3, 'basal': 3,
        'apic': 4, 'apical': 4
    }

    def __init__(self, swc_path, rng_seed=None):
        nrn.load_neuron_modules(None, None)

        self.swc_path = swc_path
        self.hobj = h.Biophys1(swc_path)
        self.rng_seed = rng_seed

        self._prng = np.random.RandomState(self.rng_seed)
        self._sections = None
        self._n_sections = None
        self._soma_pos = None
        self._seg_props = None
        self._seg_coords = None
        self._nseg = None
        self._swc_map = None
        self._axon_fixed = False
        self._axon_deleted = False


    def _copy(self):
        new_swc = SWCReader(swc_path=self.swc_path, rng_seed=self.rng_seed)

        if self._axon_fixed:
            new_swc.fix_axon()

        if self._axon_deleted:
            new_swc.delete_axon()



        return new_swc

    @property
    def sections(self):
        pass

    @property
    def n_sections(self):
        pass

    @property
    def seg_props(self):
        pass

    @property
    def seg_coords(self):
        pass

    @property
    def nseg(self):
        pass

    @property
    def soma_position(self):
        pass

    @property
    def swc_map(self):
        pass

    """
    @soma_position.setter
    def soma_position(self, coords):
        assert(len(coords) == 3)
        self.set_soma_position(coords[0], coords[1], coords[2])

    def set_soma_position(self, x, y, z):
        new_soma_coords = np.array([x, y, z])
        if self._soma_pos is not None and not np.allclose(new_soma_coords, self._soma_pos, equal_nan=True):
            # check if the coordinates are the same as before
            self._seg_coords = None

        self._soma_pos = new_soma_coords
    """

    def get_section(self, section_idx):
        pass

    def fix_axon(self):
        """Removes and refixes axon"""
        axon_diams = [self.hobj.axon[0].diam, self.hobj.axon[0].diam]
        for sec in self.hobj.all:
            section_name = sec.name().split(".")[1][:4]
            if section_name == 'axon':
                axon_diams[1] = sec.diam

        for sec in self.hobj.axon:
            h.delete_section(sec=sec)

        h.execute('create axon[2]', self.hobj)
        for index, sec in enumerate(self.hobj.axon):
            sec.L = 30
            sec.diam = 1

            self.hobj.axonal.append(sec=sec)
            self.hobj.all.append(sec=sec)  # need to remove this comment

        self.hobj.axon[0].connect(self.hobj.soma[0], 1.0, 0)
        self.hobj.axon[1].connect(self.hobj.axon[0], 1.0, 0)

        h.define_shape()

        self._sections = None
        self._n_sections = None
        self._axon_fixed = True

    def delete_axon(self):
        for sec in self.hobj.axon:
            h.delete_section(sec=sec)

        h.define_shape()

        self._sections = None
        self._n_sections = None
        self._axon_deleted = True

    def set_segment_dl(self, dl):
        """Define number of segments in a cell"""
        if self._seg_coords is not None:
            raise RuntimeError('Unable to segment the morphology after coordinates have already been calculated')
        self._nseg = 0
        for sec in self.hobj.all:
            sec.nseg = 1 + 2 * int(sec.L/(2*dl))
            self._nseg += sec.nseg  # get the total number of segments in the cell

    def choose_sections(self, section_names, distance_range, n_sections=1):
        """Similar to find_sections, but will only N=n_section number of sections_ids/x values randomly selected (may
        return less if there aren't as many sections

        :param section_names: 'soma', 'dend', 'apic', 'axon'
        :param distance_range: [float, float]: distance range of sections from the soma, in um.
        :param n_sections: int: maximum number of sections to select
        :return: [int], [float]: A list of all section_ids and a list of all segment_x values (as defined by NEURON)
            that meet the given critera.
        """
        secs, probs = self.find_sections(section_names, distance_range)
        secs_ix = self._prng.choice(secs, n_sections, p=probs)
        return self.seg_props.sec_id[secs_ix], self.seg_props.x[secs_ix]

    def find_sections(self, section_names, distance_range):
        """Retrieves a list of sections ids and section x's given a section name/type (eg axon, soma, apic, dend) and
        the distance from the soma.

        :param section_names: 'soma', 'dend', 'apic', 'axon'
        :param distance_range: [float, float]: distance range of sections from the soma, in um.
        :return: [float], [float]: A list of all section_ids and a list of all segment_x values (as defined by NEURON)
            that meet the given critera.
        """
        dmin, dmax = distance_range[0], distance_range[1]

        seg_d0 = self.seg_props.dist0
        seg_d1 = self.seg_props.dist1
        seg_length = self.seg_props.length
        seg_type = self.seg_props.type

        # Find the fractional overlap between the segment and the distance range:
        # this is done by finding the overlap between [d0,d1] and [dmin,dmax]
        # np.minimum(seg_d1,dmax) find the smaller of the two end locations
        # np.maximum(seg_d0,dmin) find the larger of the two start locations
        # np.maximum(0,overlap) is used to return zero when segments do not overlap
        # and then dividing by the segment length

        frac_overlap = np.maximum(0, (np.minimum(seg_d1, dmax) - np.maximum(seg_d0, dmin))) / seg_length
        ix_drange = np.where(frac_overlap > 0)  # find indexes with non-zero overlap
        ix_labels = np.array([], dtype=int)

        for tar_sec_label in section_names:  # find indexes within sec_labels
            sec_type = self.sec_type_swc[tar_sec_label]  # get swc code for the section label
            ix_label = np.where(seg_type == sec_type)
            ix_labels = np.append(ix_labels, ix_label)  # target segment indexes

        tar_seg_ix = np.intersect1d(ix_drange, ix_labels)  # find intersection between indexes for range and labels
        tar_seg_length = seg_length[tar_seg_ix] * frac_overlap[tar_seg_ix]  # weighted length of targeted segments
        tar_seg_prob = tar_seg_length / np.sum(tar_seg_length)  # probability of targeting segments
        return tar_seg_ix, tar_seg_prob

    def move_and_rotate(self, soma_coords=None, rotation_angles=None, inplace=False):
        old_seg_coords = self.seg_coords
        new_p0 = old_seg_coords.p0.copy()
        new_p1 = old_seg_coords.p1.copy()
        new_p05 = old_seg_coords.p05.copy()
        new_soma_pos = self.soma_position.copy()

        if rotation_angles is not None:
            assert(len(rotation_angles) == 3)
            # try to calc the euler rotation matrix around an arbitary point was causing problems, instead move coords
            # so the the soma center (p05[0]) is at the origin
            soma_pos_mat = new_soma_pos.reshape((3, 1))
            new_p0 = new_p0 - soma_pos_mat
            new_p1 = new_p1 - soma_pos_mat
            new_p05 = new_p05 - soma_pos_mat

            rotx_mat = rotation_matrix([1, 0, 0], rotation_angles[0])
            roty_mat = rotation_matrix([0, 1, 0], rotation_angles[1])
            rotz_mat = rotation_matrix([0, 0, 1], rotation_angles[2])
            rotxyz_mat = np.dot(rotx_mat, roty_mat.dot(rotz_mat))

            new_p0 = np.dot(rotxyz_mat, new_p0) + soma_pos_mat
            new_p1 = np.dot(rotxyz_mat, new_p1) + soma_pos_mat
            new_p05 = np.dot(rotxyz_mat, new_p05) + soma_pos_mat

        if soma_coords is not None:
            assert(len(soma_coords) == 3)
            soma_coords = soma_coords if isinstance(soma_coords, np.ndarray) else np.array(soma_coords)
            displacement = soma_coords - self.soma_position
            displacement = displacement.reshape((3, 1))  # Req to allow adding vector to matrix
            new_p0 += displacement
            new_p1 += displacement
            new_p05 += displacement
            new_soma_pos = soma_coords

        new_seg_coords = SegmentCoords(p0=new_p0, p1=new_p1, p05=new_p05)

        if inplace:
            self._seg_coords = new_seg_coords
            return self
        else:
            new_swc_reader = self._copy()
            new_swc_reader._seg_props = self.seg_props
            new_swc_reader._swc_map = self._swc_map
            new_swc_reader._nseg = self.nseg
            new_swc_reader._seg_coords = new_seg_coords
            new_swc_reader._soma_pos = new_soma_pos

            return new_swc_reader

    def get_coords(self, sec_id, sec_x):
        pass

    def get_swc_id(self, sec_id, sec_x):
        # use sec type and nameindex to find all rows in the swc that correspond to sec_id
        sec = self.sections[sec_id]
        sec_nameindex = self._get_sec_nameindex(sec)
        sec_type = self._get_sec_type(sec)
        filtered_swc = self.swc_map[(self.swc_map['type'] == sec_type) & (self.swc_map['nameindex'] == sec_nameindex)]
        swc_ids = filtered_swc['id'].values

        # use sec_x, a value between [0, 1], to estimate which swc_id/line to choose.
        # Note: At the moment it assumes each line in the swc is the same distance apart, making estimating the sec_x
        #  location easy by the number it appears in the squence
        if len(swc_ids) == 1:
            return swc_ids[0], sec_x
        else:
            swc_place = np.max((0.0, sec_x*len(swc_ids) - 1.0))
            swc_indx = int(np.ceil(swc_place))
            swc_id = swc_ids[swc_indx]
            swc_dist = swc_indx - swc_place
            return swc_id, swc_dist

    def _get_sec_type(self, sec):
        sec_name = sec.hname()
        sec_type_str = sec_name.split('.')[-1].split('[')[0]
        type_str = self.sec_type_swc[sec_type_str]
        return int(type_str)

    def _get_sec_nameindex(self, sec):
        sec_name = sec.hname()
        sec_type_name = sec_name.split('.')[-1]
        nameindex_str = re.search(r'\[(\d+)\]', sec_type_name).group(1)
        return int(nameindex_str)


swc_cache = {}


def get_swc(cell, morphology_dir=None, use_cache=False, dL=None):
    pass

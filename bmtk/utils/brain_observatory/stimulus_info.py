# Allen Institute Software License - This software license is the 2-clause BSD
# license plus a third clause that prohibits redistribution for commercial
# purposes without further permission.
#
# Copyright 2017. Allen Institute. All rights reserved.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions are met:
#
# 1. Redistributions of source code must retain the above copyright notice,
# this list of conditions and the following disclaimer.
#
# 2. Redistributions in binary form must reproduce the above copyright notice,
# this list of conditions and the following disclaimer in the documentation
# and/or other materials provided with the distribution.
#
# 3. Redistributions for commercial purposes are not permitted without the
# Allen Institute's written permission.
# For purposes of this license, commercial purposes is the incorporation of the
# Allen Institute's software into anything for which you will charge fees or
# other compensation. Contact terms@alleninstitute.org for commercial licensing
# opportunities.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
# ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE
# LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
# CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF
# SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS
# INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
# CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
# ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
# POSSIBILITY OF SUCH DAMAGE.
#
import itertools

import numpy as np
import scipy.ndimage.interpolation as spndi
import six
# from allensdk.api.warehouse_cache.cache import memoize
from PIL import Image

# some handles for stimulus types
DRIFTING_GRATINGS = "drifting_gratings"
DRIFTING_GRATINGS_SHORT = "dg"
DRIFTING_GRATINGS_COLOR = "#a6cee3"

STATIC_GRATINGS = "static_gratings"
STATIC_GRATINGS_SHORT = "sg"
STATIC_GRATINGS_COLOR = "#1f78b4"

NATURAL_MOVIE_ONE = "natural_movie_one"
NATURAL_MOVIE_ONE_SHORT = "nm1"
NATURAL_MOVIE_ONE_COLOR = "#b2df8a"

NATURAL_MOVIE_TWO = "natural_movie_two"
NATURAL_MOVIE_TWO_SHORT = "nm2"
NATURAL_MOVIE_TWO_COLOR = "#33a02c"

NATURAL_MOVIE_THREE = "natural_movie_three"
NATURAL_MOVIE_THREE_SHORT = "nm3"
NATURAL_MOVIE_THREE_COLOR = "#fb9a99"

NATURAL_SCENES = "natural_scenes"
NATURAL_SCENES_SHORT = "ns"
NATURAL_SCENES_COLOR = "#e31a1c"

# note that this stimulus is equivalent to LOCALLY_SPARSE_NOISE_4DEG in session
# C2 files
LOCALLY_SPARSE_NOISE = "locally_sparse_noise"
LOCALLY_SPARSE_NOISE_SHORT = "lsn"
LOCALLY_SPARSE_NOISE_COLOR = "#fdbf6f"

LOCALLY_SPARSE_NOISE_4DEG = "locally_sparse_noise_4deg"
LOCALLY_SPARSE_NOISE_4DEG_SHORT = "lsn4"
LOCALLY_SPARSE_NOISE_4DEG_COLOR = "#fdbf6f"

LOCALLY_SPARSE_NOISE_8DEG = "locally_sparse_noise_8deg"
LOCALLY_SPARSE_NOISE_8DEG_SHORT = "lsn8"
LOCALLY_SPARSE_NOISE_8DEG_COLOR = "#ff7f00"

SPONTANEOUS_ACTIVITY = "spontaneous"
SPONTANEOUS_ACTIVITY_SHORT = "sp"
SPONTANEOUS_ACTIVITY_COLOR = "#cab2d6"

# handles for stimulus names
THREE_SESSION_A = "three_session_A"
THREE_SESSION_B = "three_session_B"
THREE_SESSION_C = "three_session_C"
THREE_SESSION_C2 = "three_session_C2"

SESSION_LIST = [
    THREE_SESSION_A,
    THREE_SESSION_B,
    THREE_SESSION_C,
    THREE_SESSION_C2,
]

SESSION_STIMULUS_MAP = {
    THREE_SESSION_A: [
        DRIFTING_GRATINGS,
        NATURAL_MOVIE_ONE,
        NATURAL_MOVIE_THREE,
        SPONTANEOUS_ACTIVITY,
    ],
    THREE_SESSION_B: [
        STATIC_GRATINGS,
        NATURAL_SCENES,
        NATURAL_MOVIE_ONE,
        SPONTANEOUS_ACTIVITY,
    ],
    THREE_SESSION_C: [
        LOCALLY_SPARSE_NOISE,
        NATURAL_MOVIE_ONE,
        NATURAL_MOVIE_TWO,
        SPONTANEOUS_ACTIVITY,
    ],
    THREE_SESSION_C2: [
        LOCALLY_SPARSE_NOISE_4DEG,
        LOCALLY_SPARSE_NOISE_8DEG,
        NATURAL_MOVIE_ONE,
        NATURAL_MOVIE_TWO,
        SPONTANEOUS_ACTIVITY,
    ],
}

LOCALLY_SPARSE_NOISE_STIMULUS_TYPES = [
    LOCALLY_SPARSE_NOISE,
    LOCALLY_SPARSE_NOISE_4DEG,
    LOCALLY_SPARSE_NOISE_8DEG,
]
NATURAL_MOVIE_STIMULUS_TYPES = [
    NATURAL_MOVIE_ONE,
    NATURAL_MOVIE_TWO,
    NATURAL_MOVIE_THREE,
]

LOCALLY_SPARSE_NOISE_DIMENSIONS = {
    LOCALLY_SPARSE_NOISE: [16, 28],
    LOCALLY_SPARSE_NOISE_4DEG: [16, 28],
    LOCALLY_SPARSE_NOISE_8DEG: [8, 14],
}

LOCALLY_SPARSE_NOISE_PIXELS = {
    LOCALLY_SPARSE_NOISE: 45,
    LOCALLY_SPARSE_NOISE_4DEG: 45,
    LOCALLY_SPARSE_NOISE_8DEG: 90,
}

NATURAL_SCENES_PIXELS = (918, 1174)
NATURAL_MOVIE_PIXELS = (1080, 1920)
NATURAL_MOVIE_DIMENSIONS = (304, 608)

MONITOR_DIMENSIONS = (1200, 1920)
MONITOR_DISTANCE = 15

STIMULUS_GRAY = 127
STIMULUS_BITDEPTH = 8

# Note: the "8deg" stimulus is actually 9.3 visual degrees on a side
LOCALLY_SPARSE_NOISE_PIXEL_SIZE = {
    LOCALLY_SPARSE_NOISE: 4.65,
    LOCALLY_SPARSE_NOISE_4DEG: 4.65,
    LOCALLY_SPARSE_NOISE_8DEG: 9.3,
}

RADIANS_TO_DEGREES = 57.2958


def sessions_with_stimulus(stimulus):
    """Return the names of the sessions that contain a given stimulus."""
    pass


def stimuli_in_session(session, allow_unknown=True):
    """Return a list what stimuli are available in a given session.

    Parameters
    ----------
    session: string
        Must be one of: [
            stimulus_info.THREE_SESSION_A,
            stimulus_info.THREE_SESSION_B,
            stimulus_info.THREE_SESSION_C,
            stimulus_info.THREE_SESSION_C2
            ]
    """
    pass


def all_stimuli():
    """Return a list of all stimuli in the data set"""
    pass


class BinaryIntervalSearchTree(object):
    @staticmethod
    def from_df(input_df):
        search_list = input_df.to_dict("records")

        new_list = []
        for x in search_list:
            if x["start"] == x["end"]:
                new_list.append((x["start"], x["end"], x))
            else:
                # -.01 prevents endpoint-overlapping intervals; assigns ties to
                # intervals that start at requested index
                new_list.append((x["start"], x["end"] - 0.01, x))
        return BinaryIntervalSearchTree(new_list)

    def __init__(self, search_list):
        """Create a binary tree to search for a point within a list of
        intervals.  Assumes that the intervals are non-overlapping.  If two
        intervals share an endpoint, the left-side wins the tie.

        :param search_list: list of interval tuples; in the tuple, first
        element is interval start, then interval end (inclusive), then the
        return value for the lookup

        Example:
        bist = BinaryIntervalSearchTree([(0,.5,'A'), (1,2,'B')])
        print(bist.search(1.5))
        """

        # Double-check that the list is sorted
        search_list = sorted(search_list, key=lambda x: x[0])

        # Check that the intervals are non-overlapping (except potentially at
        # the end point)
        for x, y in zip(search_list[:-1], search_list[1:]):
            assert x[1] <= y[0]

        self.data = {}
        self.add(search_list)

    def add(self, input_list, tmp=None):
        if tmp is None:
            tmp = []

        if len(input_list) == 1:
            self.data[tuple(tmp)] = input_list[0]
        else:
            self.add(input_list[: int(len(input_list) / 2)], tmp=tmp + [0])
            self.add(input_list[int(len(input_list) / 2) :], tmp=tmp + [1])
            self.data[tuple(tmp)] = input_list[int(len(input_list) / 2) - 1]

    def search(self, fi, tmp=None):
        if tmp is None:
            tmp = []

        if (self.data[tuple(tmp)][0] <= fi) and (
            fi <= self.data[tuple(tmp)][1]
        ):
            return_val = self.data[tuple(tmp)]
        elif fi < self.data[tuple(tmp)][1]:
            return_val = self.search(fi, tmp=tmp + [0])
        else:
            return_val = self.search(fi, tmp=tmp + [1])

        assert (return_val[0] <= fi) and (fi <= return_val[1])
        return return_val


class StimulusSearch(object):
    def __init__(self, nwb_dataset):
        self.nwb_data = nwb_dataset
        self.epoch_df = nwb_dataset.get_stimulus_epoch_table()
        self.master_df = nwb_dataset.get_stimulus_table("master")
        self.epoch_bst = BinaryIntervalSearchTree.from_df(self.epoch_df)
        self.master_bst = BinaryIntervalSearchTree.from_df(self.master_df)

    def search(self, fi):
        try:
            # Look in fine-grain tree:
            search_result = self.master_bst.search(fi)
            return search_result
        except KeyError:
            # Current frame not found in a fine-grain interval;
            #   see if it is unregistered to a coarse-grain epoch:
            try:
                # THis will thow KeyError if not in coarse-grain epoch
                self.epoch_bst.search(fi)

                # Frame is in a coarse-grain  epoch, but not a fine grain
                #   interval; look backwards to find most recent find nearest
                #   matching interval
                if fi < self.epoch_df.iloc[0]["start"]:
                    return None
                else:
                    return self.search(fi - 1)

            except KeyError:
                # Frame is unregistered at the coarse level; return None
                return None


def rotate(X, Y, theta):
    pass


def get_spatial_grating(
    height=None,
    aspect_ratio=None,
    ori=None,
    pix_per_cycle=None,
    phase=None,
    p2p_amp=2,
    baseline=0,
):
    pass


# def grating_to_screen(self, phase, spatial_frequency, orientation, **kwargs):


def get_spatio_temporal_grating(t, temporal_frequency=None, **kwargs):
    pass


def map_template_coordinate_to_monitor_coordinate(
    template_coord, monitor_shape, template_shape
):
    pass


def map_monitor_coordinate_to_template_coordinate(
    monitor_coord, monitor_shape, template_shape
):
    pass


def lsn_coordinate_to_monitor_coordinate(
    lsn_coordinate, monitor_shape, stimulus_type
):
    pass


def monitor_coordinate_to_lsn_coordinate(
    monitor_coordinate, monitor_shape, stimulus_type
):
    pass


def natural_scene_coordinate_to_monitor_coordinate(
    natural_scene_coordinate, monitor_shape
):
    pass


def natural_movie_coordinate_to_monitor_coordinate(
    natural_movie_coordinate, monitor_shape
):
    pass


def map_stimulus_coordinate_to_monitor_coordinate(
    template_coordinate, monitor_shape, stimulus_type
):
    pass


def monitor_coordinate_to_natural_movie_coordinate(
    monitor_coordinate, monitor_shape
):
    pass


def map_monitor_coordinate_to_stimulus_coordinate(
    monitor_coordinate, monitor_shape, stimulus_type
):
    pass


def map_stimulus(
    source_stimulus_coordinate,
    source_stimulus_type,
    target_stimulus_type,
    monitor_shape,
):
    pass


def translate_image_and_fill(img, translation=(0, 0)):
    # first coordinate is horizontal, second is vertical

    pass


class Monitor(object):
    def __init__(self, n_pixels_r, n_pixels_c, panel_size, spatial_unit):
        self.spatial_unit = spatial_unit
        if spatial_unit == "cm":
            self.spatial_conversion_factor = 1.0
        else:
            raise NotImplementedError  # pragma: no cover

        self._panel_size = panel_size
        self.n_pixels_r = n_pixels_r
        self.n_pixels_c = n_pixels_c
        self._mask = None

    @property
    def mask(self):
        pass

    @property
    def panel_size(self):
        pass

    @property
    def aspect_ratio(self):
        pass

    @property
    def height(self):
        pass

    @property
    def width(self):
        pass

    def set_spatial_unit(self, new_unit):
        pass

    @property
    def pixel_size(self):
        pass

    def pixels_to_visual_degrees(
        self, n, distance_from_monitor, small_angle_approximation=True
    ):
        pass

    def visual_degrees_to_pixels(
        self, vd, distance_from_monitor, small_angle_approximation=True
    ):
        pass

    def lsn_image_to_screen(
        self,
        img,
        stimulus_type,
        origin="lower",
        background_color=STIMULUS_GRAY,
        translation=(0, 0),
    ):
        # assert img.dtype == np.uint8

        pass

    def natural_scene_image_to_screen(
        self, img, origin="lower", translation=(0, 0)
    ):
        pass

    def natural_movie_image_to_screen(
        self, img, origin="lower", translation=(0, 0)
    ):
        pass

    def spatial_frequency_to_pix_per_cycle(
        self, spatial_frequency, distance_from_monitor
    ):
        # How many cycles do I want to see post warp:
        pass

    def grating_to_screen(
        self,
        phase,
        spatial_frequency,
        orientation,
        distance_from_monitor,
        p2p_amp=256,
        baseline=127,
        translation=(0, 0),
    ):
        pass

    def get_mask(self):
        pass

    def show_image(
        self, img, ax=None, show=True, mask=False, warp=False, origin="lower"
    ):
        pass

    def map_stimulus(
        self,
        source_stimulus_coordinate,
        source_stimulus_type,
        target_stimulus_type,
    ):
        pass


class ExperimentGeometry(object):
    def __init__(
        self, distance, mon_height_cm, mon_width_cm, mon_res, eyepoint
    ):
        self.distance = distance
        self.mon_height_cm = mon_height_cm
        self.mon_width_cm = mon_width_cm
        self.mon_res = mon_res
        self.eyepoint = eyepoint

        self._warp_coordinates = None

    @property
    def warp_coordinates(self):
        pass

    def generate_warp_coordinates(self):
        pass


class BrainObservatoryMonitor(Monitor):
    """
    http://help.brain-map.org/display/observatory/Documentation?preview=/10616846/10813485/VisualCoding_VisualStimuli.pdf  # noqa: E501
    https://www.cnet.com/products/asus-pa248q/specs/
    """

    def __init__(self, experiment_geometry=None):
        height, width = MONITOR_DIMENSIONS

        super(BrainObservatoryMonitor, self).__init__(
            height, width, 61.214, "cm"
        )

        if experiment_geometry is None:
            self.experiment_geometry = ExperimentGeometry(
                distance=float(MONITOR_DISTANCE),
                mon_height_cm=self.height,
                mon_width_cm=self.width,
                mon_res=(self.n_pixels_c, self.n_pixels_r),
                eyepoint=(0.5, 0.5),
            )
        else:
            self.experiment_geometry = experiment_geometry

    def lsn_image_to_screen(self, img, **kwargs):
        pass

    def warp_image(self, img, **kwargs):
        pass

    def grating_to_screen(
        self, phase, spatial_frequency, orientation, **kwargs
    ):
        pass

    def pixels_to_visual_degrees(self, n, **kwargs):
        pass

    def visual_degrees_to_pixels(self, vd, **kwargs):
        pass


def warp_stimulus_coords(
    vertices,
    distance=15.0,
    mon_height_cm=32.5,
    mon_width_cm=51.0,
    mon_res=(1920, 1200),
    eyepoint=(0.5, 0.5),
):
    """
    For a list of screen vertices, provides a corresponding list of texture
    coordinates.

    Parameters
    ----------
    vertices: numpy.ndarray
        [[x0,y0], [x1,y1], ...] A set of vertices to  convert to texture
        positions.
    distance: float
        distance from the monitor in cm.
    mon_height_cm: float
        monitor height in cm
    mon_width_cm: float
        monitor width in cm
    mon_res: tuple
        monitor resolution (x,y)
    eyepoint: tuple

    Returns
    -------
    np.ndarray
        x,y coordinates shaped like the input that describe what pixel
        coordinates are displayed an the input coordinates after warping the
        stimulus.

    """
    pass


def make_display_mask(display_shape=(1920, 1200)):
    """Build a display-shaped mask that indicates which pixels are on screen
    after warping the stimulus.
    """
    pass


def mask_stimulus_template(
    template_display_coords, template_shape, display_mask=None, threshold=1.0
):
    """Build a mask for a stimulus template of a given shape and display
    coordinates that indicates which part of the template is on screen after
    warping.

    Parameters
    ----------
    template_display_coords: list
        list of (x,y) display coordinates

    template_shape: tuple
        (width,height) of the display template

    display_mask: np.ndarray
        boolean 2D mask indicating which display coordinates are on screen
        after warping.

    threshold: float
        Fraction of pixels associated with a template display coordinate that
        should remain on screen to count as belonging to the mask.

    Returns
    -------
    tuple: (template mask, pixel fraction)
    """
    pass

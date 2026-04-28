# Copyright 2017. Allen Institute. All rights reserved
#
# Redistribution and use in source and binary forms, with or without modification, are permitted provided that the
# following conditions are met:
#
# 1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following
# disclaimer.
#
# 2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following
# disclaimer in the documentation and/or other materials provided with the distribution.
#
# 3. Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote
# products derived from this software without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANwhile (itercount < max_iter) and (n_pass < np.ceil(ndraws_tot / 5000)):Y EXPRESS OR IMPLIED WARRANTIES,
# INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
# DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
# SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
# SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY,
# WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
# OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
#
import numpy as np
import math
# import nrrd
import matplotlib.pyplot as plt
from collections import defaultdict
from types import SimpleNamespace

try:
    from sklearn.neighbors import KDTree
except ImportError:
    pass

try: 
    import nrrd
except ImportError:
    pass



class CellLocations(object):
    # Added class to facilitate checking of new locations against already placed locations in other populations for
    # the purpose of ensuring a minimum distance.
    # Only a unique minimum distance is allowed per network (populations sharing the same physical space) and must be
    # set before adding placements
    # Original functions outside of class are retained for compatibility with continued usage of non-class approach
    # for simpler situations.
    def __init__(self, name, dmin=0.00):
        # Currently only allowing a unique dmin
        self._name = name
        self._dmin = dmin
        self._CCF_orientation = True
        #self._all_positions = [np.array([]).reshape(0, 3)]
        self._all_positions =[]
        self._all_pop_names = []
    
    @property
    def dmin(self):
        pass
    
    @property
    def CCF_orientation(self):
        pass

    '''
    @property
    def pop_positions(self,pop_name):
        
        return
    '''

    @dmin.setter
    def dmin(self, value):
        pass
    
    @CCF_orientation.setter
    def CCF_orientation(self, value):
        pass

    def add_positions_nrrd(self, nrrd_filename, max_dens_per_mm3, pop_names, partitions=[1], split_bilateral=None,
                          method='prog', verbose = False):

        pass

    def add_positions_columnar(self, pop_names, partitions=[1], N=1, center=[0.0, 50.0, 0.0], height = 100.0,
                               min_radius = 0.0, max_radius = 1.0, method='prog', verbose=False):
        pass


    def add_positions_rect_prism(self, pop_names, partitions=[1], N=1, center=[0.0, 50.0, 0.0], height=20.0,
                               x_length=100.0, z_length=100.0, method='prog', verbose=False):
        pass

    def add_positions_ellipsoid(self, pop_names, partitions=[1], N=1, center=[0.0, 50.0, 0.0], height=50.0,
                               x_length=100.0, z_length=200.0, method='prog', verbose=False):
        pass


    def plot_locs (self):
        pass

    def add_positions(self, pop_names, positions_pop):
        pass

def positions_columinar(N=1, center=[0.0, 50.0, 0.0], height=100.0, min_radius=0.0, max_radius=1.0, plot=False):
    """Returns a set of random x,y,z coordinates within a given cylinder or cylindrical ring.
    Height is given as the y (index 1) coordinates.

    :param N: Number of points to return
    :param center: center of sphere
    :param height: maximum length of sphere (y coord)
    :param min_radius: minimum horizontal radius on x-z plane
    :param max_radius: maximum horizontal radius on x-z plane
    :return: A (N, 3) matrix
    """
    pass

positions_columnar = positions_columinar

def positions_rect_prism(N=1, center=[0.0, 50.0, 0.0], height=20.0, x_length=100.0, z_length=100.0, plot=False):
    """Returns a set of random x,y,z coordinates within a rectangular prism.
    Height is given as the y (index 1) coordinates.

    :param N: Number of points to return
    :param center: center of rectangular prism
    :param height: height of prism (y-coordinate)
    :param x_length: length of prism in x
    :param z_length: length of prism in z
    :return: A (N, 3) matrix
    """

    x = center[0] + x_length * (np.random.random([N]) - 0.5)
    z = center[2] + z_length * (np.random.random([N]) - 0.5)
    y = center[1] + height * (np.random.random([N]) - 0.5)
    if plot:
        fig, ax = plt.subplots(1,2,figsize=(9,12), subplot_kw={'projection':'3d'})
        plot_positions(x, z, y, ax[0], labels=['X','Z','Y'])
        ax[0].set_title('Side view')
        ax[0].view_init(elev=5., azim=-90)

        plot_positions(x, z, y, ax[1], labels=['X','Z','Y'])
        ax[1].set_title('Top view')
        ax[1].view_init(elev=90., azim=-90)

    return np.column_stack((x, y, z))

def positions_ellipsoid (N=1, center=[0.0, 50.0, 0.0], height=50, x_length=100.0, z_length=200.0, plot=False):
    """Returns a set of random x,y,z coordinates within an ellipsoid. Height is given as the y (index 1) coordinates.

    :param N: Number of points to return
    :param center: center of ellipsoid
    :param height: height of ellipsoid (y-coordinate)
    :param x_length: length of ellipsoid in x
    :param z_length: length of ellipsoid in z
    :return: A (N, 3) matrix
    """
    pass

def positions_cuboid(N=1, center=[0.0, 0.0, 0.0], height=100.0, xside_length=100.0, yside_length=100.0, min_dist=20.0,
                     plot = False):
    """This function distributes the cells in a 3D cuboid (x,y,z sides may have different lengths). The method used
    assures cells cannot be placed too close to one another (must be > min_dist apart)
    WARNING: If cell density is high and there is more than 1 population of cells, there is a high chance cells will be
    placed on top of one another. You can use positions_list() to avoid this...

    Written by Ben Latimer at University of Missouri (latimerb@missouri.edu)

    :return: A (N, 3) matrix
    """
    pass


def positions_list(positions=np.array([(0, 0, 0), (0, 0, 1)])):
    """This function is designed to be used with an externally supplied array of x,y,z coordinates. It is useful to
    avoid cell overlap in high density situations or to make some unique geometry. After you create each population,
    delete those positions from the "master" list of coordinates. This will assure that no cells are placed on top of
    one another.

    Written by Ben Latimer at University of Missouri (latimerb@missouri.edu)

    :param positions:
    :return:
    """

    x = positions[:, 0]
    y = positions[:, 1]
    z = positions[:, 2]

    return np.column_stack((x, y, z))


def positions_density_matrix(mat, position_scale=np.array([[1,0,0],[0,1,0],[0,0,1]]), origin=np.array([0,0,0]),
                             plot=False, CCF_orientation=False, dmin=0.0, method='prog',
                             existing_positions=np.array([]).reshape(0, 3), verbose=False):
    """This function places random x,y,z coordinates according to a supplied 3D array of densities (cells/mm^3).
    The optional position_scale parameter defines a transformation matrix A to physical space such that::
    
        [x_phys, y_phys, z_phys] = A * [x_mat, y_mat, z_mat]

    Note: position_scale and output coordinates are in units of microns, while density is specified in mm^3.

    :param mat: A 3-dimensional matrix of densities (cells/mm^3)
    :param position_scale: A (3, 3) matrix (microns)
    :param plot: Generates a plot of the cell locations when set to True
    :param CCF_orientation: if True, plot will be oriented for Allen atlas common coordinate framework
           See https://help.brain-map.org/display/mouseconnectivity/API#API-DownloadAtlas3-DReferenceModels
    :param dmin: Minimum distance allowed between cell centers - using this function can severely slow down cell
           placement, especially as we approach the maximal possible density for this minimum distance
    :param verbose: If set to true, prints every 100 units placed for monitoring progress

    :return: A (N, 3) matrix (microns)
    """
    pass

def positions_dmin_prog(mat=None, position_scale=np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1]]), N=None, vol_tot=None, sampling_func=None,
                              dmin=0.0, existing_positions=np.array([]).reshape(0, 3), verbose=False):
    """This function places random x,y,z coordinates with a minimal distance according to a supplied 3D array of
    densities (cells/mm^3) using progressive sampling.
    The optional position_scale parameter defines a transformation matrix A to physical space such that:
    
        [x_phys, y_phys, z_phys] = A * [x_mat, y_mat, z_mat]

    Note: position_scale and output coordinates are in units of microns, while density is specified in mm^3.

    :param mat: A 3-dimensional matrix of densities (cells/mm^3)
    :param position_scale: A (3, 3) matrix (microns)
    :param plot: Generates a plot of the cell locations when set to True
    :param CCF_orientation: if True, plot will be oriented for Allen atlas common coordinate framework
           See https://help.brain-map.org/display/mouseconnectivity/API#API-DownloadAtlas3-DReferenceModels
    :param dmin: Minimum distance allowed between cell centers (microns) - using this function can severely slow down cell
           placement, especially as we approach the maximal possible density for this minimum distance

    :return: A (N, 3) matrix (microns)
    """
    pass

def positions_dmin_lattice(mat, position_scale=np.array([0,0,0]), N=1, vol_tot=None, dmin=0.0,
                           existing_positions=np.array([]).reshape(0, 3), filter_func=None, verbose=False):
    '''Packing with a minimum distance, starting from a hexagonal close packing lattice
    
    :param x_box, y_box, z_box: size of each dimension of lattice box to be generated (microns)
    :param N: number of points to be placed
    '''
    pass


def positions_nrrd (nrrd_filename, max_dens_per_mm3, split_bilateral=None, dmin = 0.0, CCF_orientation=True, plot=False, method='prog',
                    existing_positions=np.array([]).reshape(0, 3), verbose=False):
    '''Generates random cell positions based on a .nrrd file. Matrix values are interpreted as cell densities
    for each voxel. The maximum density is scaled to max_dens_per_mm3 (cells/mm^3).
    If the .nrrd file is a structural mask, cells will be placed uniformly at max_dens_per_mm3 within the
    structure geometry.
    
    By default, only one hemisphere is shown, but this can be disabled by setting bilateral=True.

    :param nrrd_filename: path to .nrrd file
    :param max_dens_per_mm3: desired density at maximum value of nrrd array (cells/mm^3)
    :param split_bilateral: return only unilateral structure by removing half of the array along the given axis.
            If no splitting is desired, pass in None
    :return: A (N, 3) matrix (microns)
    '''
    pass

def xiter_random(N=1, min_x=0.0, max_x=1.0):
    pass

def plot_positions(x,y,z,ax,labels,pop_name=None):
    # Do plot a verification for each of these helper functions

    ax.scatter(x,y,z, marker='.', s=5, label=pop_name)

    ax.set_xlabel(labels[0])
    ax.set_ylabel(labels[1])
    ax.set_zlabel(labels[2])
def hcp(x_n, y_n, z_n, r):
    # Hexagonal close packing lattice generation
    pass

def partition_locations(positions, partitions):
    # Assign positions to subpopulations based on probabilities
    pass



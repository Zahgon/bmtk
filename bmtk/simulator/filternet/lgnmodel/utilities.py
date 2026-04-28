import array
import skimage.transform as transform
import numpy as np


def get_vanhateren(filename, src_dir):
    pass


def convert_tmin_tmax_framerate_to_trange(t_min, t_max, frame_rate):
    duration = t_max-t_min
    number_of_frames = duration*frame_rate  # Assumes t_min/t_max in same time units as frame_rate
    dt = 1./frame_rate
    return t_min+np.arange(number_of_frames+1)*dt


def get_rotation_matrix(rotation, shape):
    """Angle in degrees"""
    shift_y, shift_x = np.array(shape) / 2.
    tf_rotate = transform.SimilarityTransform(rotation=np.deg2rad(rotation))
    tf_shift = transform.SimilarityTransform(translation=[-shift_x, -shift_y])
    tf_shift_inv = transform.SimilarityTransform(translation=[shift_x, shift_y])
    return (tf_shift + (tf_rotate + tf_shift_inv))


def get_translation_matrix(translation):
    shift_x, shift_y = translation
    tf_shift = transform.SimilarityTransform(translation=[-shift_x, shift_y])
    return tf_shift


def get_scale_matrix(scale, shape):
    pass


def apply_transformation_matrix(image, matrix):
    return transform.warp(image, matrix)


def get_convolution_ind(curr_fi, flipped_t_inds, kernel, data):
    
    pass


def get_convolution(t, frame_rate, flipped_t_inds, kernel, data):
    # Get frame indices: 
    pass

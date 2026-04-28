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
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES,
# INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
# DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
# SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
# SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY,
# WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
# OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
#
import numpy as np
import re

from .nest_utils import nest_version

# GLIFs are built-in NEST models in version 2.20 and above.
ver_major = nest_version[0]
ver_minor = nest_version[1] if nest_version[1] is not None else 0
built_in_glifs = ver_major >= 3 or (ver_major == 2 and ver_minor >= 20)


def lif_aibs_converter(config, tau_syn=[5.5, 8.5, 2.8, 5.8]):
    """

    :param config:
    :return:
    """
    pass


def lif_asc_aibs_converter(config, tau_syn=[5.5, 8.5, 2.8, 5.8]):
    """

    :param config:
    :return:
    """
    pass


def lif_r_aibs_converter(config):
    """

    :param config:
    :return:
    """
    pass


def lif_r_asc_aibs_converter(config):
    """Creates a nest glif_lif_r_asc object"""
    pass


def lif_r_asc_a_aibs_converter(config):
    """Creates a nest glif_lif_r_asc_a object"""
    pass


# synaptic ports testing
def lif_psc_aibs_converter(config, syn_tau=[5.5, 8.5, 2.8, 5.8]):
    """Creates a nest glif_lif_psc object"""
    pass


def lif_r_psc_aibs_converter(config, syn_tau=[5.5, 8.5, 2.8, 5.8]):
    """Creates a nest glif_lif_r_psc object"""
    pass


def lif_asc_psc_aibs_converter(config, syn_tau=[5.5, 8.5, 2.8, 5.8]):
    """Creates a nest glif_lif_asc_psc object"""
    pass


def lif_r_asc_psc_aibs_converter(config, syn_tau=[5.5, 8.5, 2.8, 5.8]):
    """Creates a nest glif_lif_r_asc_psc object"""
    pass


def lif_r_asc_a_psc_aibs_converter(config, syn_tau=[5.5, 8.5, 2.8, 5.8]):
    """Creates a nest glif_lif_r_asc_a_psc object"""
    pass


converter_map = {
    'nest:glif_lif': lif_aibs_converter,
    'nest:glif_lif_r': lif_r_aibs_converter,
    'nest:glif_lif_asc': lif_asc_aibs_converter,
    'nest:glif_lif_r_asc': lif_r_asc_aibs_converter,
    'nest:glif_lif_r_asc_a': lif_r_asc_a_aibs_converter,
    'nest:glif_lif_psc': lif_psc_aibs_converter,
    'nest:glif_lif_r_psc': lif_r_psc_aibs_converter,
    'nest:glif_lif_asc_psc': lif_asc_psc_aibs_converter,
    'nest:glif_lif_r_asc_psc': lif_r_asc_psc_aibs_converter,
    'nest:glif_lif_r_asc_a_psc': lif_r_asc_a_psc_aibs_converter
}


def converter_modules(model_template, dynamics_params):
    pass


def converter_builtin(model_template, dynamics_params):
    pass


convert_aibs2nest = converter_builtin if built_in_glifs else converter_modules
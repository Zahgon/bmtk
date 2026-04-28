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
from neuron import h

from bmtk.simulator.bionet.pyfunction_cache import add_synapse_model
from bmtk.simulator.bionet.nrn import *


def exp2syn(syn_params, xs, secs):
    """Create a list of exp2syn synapses

    :param syn_params: parameters of a synapse
    :param xs: list of normalized distances along the section
    :param secs: target sections
    :return: list of NEURON synpase objects
    """
    pass


def Exp2Syn(syn_params, sec_x, sec_id):
    """Create a list of exp2syn synapses

    :param syn_params: parameters of a synapse
    :param sec_x: normalized distance along the section
    :param sec_id: target section
    :return: NEURON synapse object
    """
    syn = h.Exp2Syn(sec_x, sec=sec_id)
    syn.e = syn_params['erev']
    syn.tau1 = syn_params['tau1']
    syn.tau2 = syn_params['tau2']
    return syn



@synapse_model
def stp1syn(syn_params, xs, secs):
    pass


@synapse_model
def stp2syn(syn_params, x, sec):
    pass


@synapse_model
def stp3syn(syn_params, xs, secs):
    pass


@synapse_model
def stp4syn(syn_params, xs, secs):
    pass


@synapse_model
def stp5syn(syn_params, x, sec):  # temporary
    pass


def stp5isyn(syn_params, xs, secs): # temporary
    pass


@synapse_model
def tmgsyn(syn_params, xs, secs):
    pass


@synapse_model
def expsyn(syn_params, x, sec):
    """Create a list of expsyn synapses

    :param syn_params: parameters of a synapse (dict)
    :param x: normalized distance along the section (float)
    :param sec: target section (hoc object)
    :return: synapse objects
    """
    pass


@synapse_model
def exp1syn(syn_params, xs, secs):
    pass


@synapse_model
def exp1isyn(syn_params, xs, secs):
    pass


add_synapse_model(Exp2Syn, 'exp2syn', overwrite=False)
add_synapse_model(Exp2Syn, overwrite=False)

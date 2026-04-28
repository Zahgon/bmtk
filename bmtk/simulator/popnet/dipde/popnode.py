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


class SimNode(object):
    def __init__(self, node_id, graph, network, params):
        self._node_id = node_id
        self._graph = graph
        self._graph_params = params
        self._node_type_id = params['node_type_id']
        self._network = network
        self._updated_params = {}

        self._model_params = {}

    @property
    def node_id(self):
        return self._node_id

    @property
    def node_type_id(self):
        pass

    @property
    def network(self):
        """Name of network node belongs too."""
        pass

    @property
    def model_params(self):
        """Parameters (json file, nml, dictionary) that describe a specific node"""
        pass

    @model_params.setter
    def model_params(self, value):
        pass

    def __contains__(self, item):
        pass

    def __getitem__(self, item):
        pass


class PopNode(SimNode):
    def __init__(self, node_id, graph, network, params):
        self._graph = graph
        self._node_id = node_id
        self._network = network
        self._graph_params = params

        self._dynamics_params = {}
        self._updated_params = {'dynamics_params': self._dynamics_params}

        self._gids = set()

    @property
    def node_id(self):
        return self._node_id

    @property
    def pop_id(self):
        pass

    @property
    def network(self):
        pass

    @property
    def dynamics_params(self):
        return self._dynamics_params

    @dynamics_params.setter
    def dynamics_params(self, value):
        self._dynamics_params = value

    @property
    def is_internal(self):
        pass

    def __getitem__(self, item):
        pass

    def add_gid(self, gid):
        pass

    def get_gids(self):
        return list(self._gids)


class InternalNode(PopNode):
    @property
    def tau_m(self):
        pass

    @tau_m.setter
    def tau_m(self, value):
        #return self['tau_m']
        pass

    @property
    def v_max(self):
        pass

    @v_max.setter
    def v_max(self, value):
        pass

    @property
    def dv(self):
        pass

    @dv.setter
    def dv(self, value):
        pass

    @property
    def v_min(self):
        pass

    @v_min.setter
    def v_min(self, value):
        pass

    @property
    def is_internal(self):
        pass

    def __repr__(self):
        pass


class ExternalPopulation(PopNode):
    def __init__(self, node_id, graph, network, params):
        super(ExternalPopulation, self).__init__(node_id, graph, network, params)
        self._firing_rate = -1
        if 'firing_rate' in params:
            self._firing_rate = params['firing_rate']

    @property
    def firing_rate(self):
        pass

    @property
    def is_firing_rate_set(self):
        pass

    @firing_rate.setter
    def firing_rate(self, rate):
        pass

    @property
    def is_internal(self):
        pass

    def __repr__(self):
        pass


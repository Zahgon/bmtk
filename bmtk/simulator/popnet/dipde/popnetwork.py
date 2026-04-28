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
import os
import json
import numpy as np

from bmtk.simulator.core.simulator_network import SimNetwork
from bmtk.simulator.popnet.dipde import utils as poputils
from bmtk.simulator.popnet.dipde.sonata_adaptors import PopEdgeAdaptor

from dipde.internals.internalpopulation import InternalPopulation
from dipde.internals.externalpopulation import ExternalPopulation
from dipde.internals.connection import Connection


class Population(object):
    def __init__(self, pop_id):
        self._pop_id = pop_id
        self._nodes = []
        self._params = None

        self._dipde_obj = None

    def add_node(self, pnode):
        self._nodes.append(pnode)
        if self._params is None and pnode.dynamics_params is not None:
            self._params = pnode.dynamics_params.copy()

    @property
    def pop_id(self):
        pass

    @property
    def dipde_obj(self):
        pass

    @property
    def record(self):
        return True

    def build(self):
        params = self._nodes[0].dynamics_params
        self._dipde_obj = InternalPopulation(**params)

    def get_gids(self):
        for node in self._nodes:
            yield node.node_id

    def __getitem__(self, item):
        pass

    def __setitem__(self, key, value):
        pass

    def __repr__(self):
        pass


class ExtPopulation(Population):
    def __init__(self, pop_id):
        super(ExtPopulation, self).__init__(pop_id)
        self._firing_rate = None

    @property
    def record(self):
        return False

    @property
    def firing_rate(self):
        pass

    @firing_rate.setter
    def firing_rate(self, value):
        pass

    def build(self, firing_rate):
        if firing_rate is not None:
            self._firing_rate = firing_rate

        self._dipde_obj = ExternalPopulation(firing_rate)


class PopEdge(object):
    def __init__(self, edge, property_map, graph):
        self._edge = edge
        self._prop_map = property_map
        self._graph = graph

    @property
    def nsyns(self):
        # TODO: Use property map
        return self._edge['nsyns']

    @property
    def delay(self):
        pass

    @property
    def weight(self):
        pass


class PopConnection(object):
    def __init__(self, src_pop, trg_pop):
        self._src_pop = src_pop
        self._trg_pop = trg_pop
        self._edges = []

        self._dipde_conn = None

    def add_edge(self, edge):
        self._edges.append(edge)

    def build(self):
        edge = self._edges[0]
        self._dipde_conn = Connection(self._src_pop._dipde_obj, self._trg_pop._dipde_obj, edge.nsyns, edge.delay,
                                      edge.syn_weight)

    @property
    def dipde_obj(self):
        pass


class PopNetwork(SimNetwork):
    def __init__(self, group_by='node_type_id', **properties):
        super(PopNetwork, self).__init__()

        self.__all_edges = []
        self._group_key = group_by
        self._gid_table = {}
        self._edges = {}
        self._target_edges = {}
        self._source_edges = {}

        self._params_cache = {}
        self._dipde_pops = {}
        self._external_pop = {}
        self._all_populations = []
        self._nodeid2pop_map = {}

        self._connections = {}
        self._external_connections = {}
        self._all_connections = []

    @property
    def target_simulator(self):
        pass

    @property
    def populations(self):
        pass

    @property
    def connections(self):
        pass

    @property
    def internal_populations(self):
        pass

    def _register_adaptors(self):
        super(PopNetwork, self)._register_adaptors()
        self._edge_adaptors['sonata'] = PopEdgeAdaptor

    def build_nodes(self):
        if self._group_key == 'node_id' or self._group_key is None:
            self._build_nodes()
        else:
            self._build_nodes_grouped()

    def _build_nodes(self):
        for node_pop in self.node_populations:
            if node_pop.internal_nodes_only:
                nid2pop_map = {}
                for node in node_pop.get_nodes():
                    pop = Population(node.node_id)
                    pop.add_node(node)
                    pop.build()

                    self._dipde_pops[node.node_id] = pop
                    self._all_populations.append(pop)
                    nid2pop_map[node.node_id] = pop

                self._nodeid2pop_map[node_pop.name] = nid2pop_map

    def _build_nodes_grouped(self):
        # Organize every single sonata-node into a given population.
        for node_pop in self.node_populations:
            nid2pop_map = {}
            if node_pop.internal_nodes_only:
                for node in node_pop.get_nodes():
                    pop_key = node[self._group_key]
                    if pop_key not in self._dipde_pops:
                        pop = Population(pop_key)
                        self._dipde_pops[pop_key] = pop
                        self._all_populations.append(pop)

                    pop = self._dipde_pops[pop_key]
                    pop.add_node(node)
                    nid2pop_map[node.node_id] = pop

                self._nodeid2pop_map[node_pop.name] = nid2pop_map

            for dpop in self._dipde_pops.values():
                dpop.build()

    def build_recurrent_edges(self):
        recurrent_edge_pops = [ep for ep in self._edge_populations if not ep.virtual_connections]

        for edge_pop in recurrent_edge_pops:
            if edge_pop.recurrent_connections:
                src_pop_maps = self._nodeid2pop_map[edge_pop.source_nodes]
                trg_pop_maps = self._nodeid2pop_map[edge_pop.target_nodes]
                for edge in edge_pop.get_edges():
                    src_pop = src_pop_maps[edge.source_node_id]
                    trg_pop = trg_pop_maps[edge.target_node_id]
                    conn_key = (src_pop, trg_pop)
                    if conn_key not in self._connections:
                        conn = PopConnection(src_pop, trg_pop)
                        self._connections[conn_key] = conn
                        self._all_connections.append(conn)

                    self._connections[conn_key].add_edge(edge)

            elif edge_pop.mixed_connections:
                raise NotImplementedError()

        for conn in self._connections.values():
            conn.build()

    def find_edges(self, source_nodes=None, target_nodes=None):
        # TODO: Move to parent
        selected_edges = self._edge_populations[:]

        if source_nodes is not None:
            selected_edges = [edge_pop for edge_pop in selected_edges if edge_pop.source_nodes == source_nodes]

        if target_nodes is not None:
            selected_edges = [edge_pop for edge_pop in selected_edges if edge_pop.target_nodes == target_nodes]

        return selected_edges

    def add_spike_trains(self, spike_trains, node_set):
        # Build external node populations
        src_nodes = [node_pop for node_pop in self.node_populations if node_pop.name in node_set.population_names()]
        for node_pop in src_nodes:
            pop_name = node_pop.name
            if node_pop.name not in self._external_pop:
                external_pop_map = {}
                src_pop_map = {}
                for node in node_pop.get_nodes():
                    pop_key = node[self._group_key]
                    if pop_key not in external_pop_map:
                        pop = ExtPopulation(pop_key)
                        external_pop_map[pop_key] = pop
                        self._all_populations.append(pop)

                    pop = external_pop_map[pop_key]
                    pop.add_node(node)
                    src_pop_map[node.node_id] = pop

                self._nodeid2pop_map[pop_name] = src_pop_map

                firing_rates = poputils.get_firing_rates(external_pop_map.values(), spike_trains)
                self._external_pop[pop_name] = external_pop_map
                for dpop in external_pop_map.values():
                    dpop.build(firing_rates[dpop.pop_id])

            else:
                # TODO: Throw error spike trains should only be called once per source population
                # external_pop_map = self._external_pop[pop_name]
                src_pop_map = self._nodeid2pop_map[pop_name]

            unbuilt_connections = []
            for source_reader in src_nodes:
                for edge_pop in self.find_edges(source_nodes=source_reader.name):
                    trg_pop_map = self._nodeid2pop_map[edge_pop.target_nodes]
                    for edge in edge_pop.get_edges():
                        src_pop = src_pop_map[edge.source_node_id]
                        trg_pop = trg_pop_map[edge.target_node_id]
                        conn_key = (src_pop, trg_pop)
                        if conn_key not in self._external_connections:
                            pconn = PopConnection(src_pop, trg_pop)
                            self._external_connections[conn_key] = pconn
                            unbuilt_connections.append(pconn)
                            self._all_connections.append(pconn)

                        #pop_edge = PopEdge(edge, prop_maps[edge.group_id], self)
                        self._external_connections[conn_key].add_edge(edge)

            for pedge in unbuilt_connections:
                pedge.build()

    def add_rates(self, rates, node_set):
        if self._group_key == 'node_id':
            id_lookup = lambda n: n.node_id
        else:
            id_lookup = lambda n: n[self._group_key]

        src_nodes = [node_pop for node_pop in self.node_populations if node_pop.name in node_set.population_names()]
        for node_pop in src_nodes:
            pop_name = node_pop.name
            if node_pop.name not in self._external_pop:
                external_pop_map = {}
                src_pop_map = {}
                for node in node_pop.get_nodes():
                    pop_key = id_lookup(node)
                    if pop_key not in external_pop_map:
                        pop = ExtPopulation(pop_key)
                        external_pop_map[pop_key] = pop
                        self._all_populations.append(pop)

                    pop = external_pop_map[pop_key]
                    pop.add_node(node)
                    src_pop_map[node.node_id] = pop

                self._nodeid2pop_map[pop_name] = src_pop_map

                self._external_pop[pop_name] = external_pop_map
                for dpop in external_pop_map.values():
                    firing_rates = rates.get_rate(dpop.pop_id)
                    dpop.build(firing_rates)

            else:
                # TODO: Throw error spike trains should only be called once per source population
                # external_pop_map = self._external_pop[pop_name]
                src_pop_map = self._nodeid2pop_map[pop_name]

            unbuilt_connections = []
            for source_reader in src_nodes:
                for edge_pop in self.find_edges(source_nodes=source_reader.name):
                    trg_pop_map = self._nodeid2pop_map[edge_pop.target_nodes]
                    for edge in edge_pop.get_edges():
                        src_pop = src_pop_map[edge.source_node_id]
                        trg_pop = trg_pop_map[edge.target_node_id]
                        conn_key = (src_pop, trg_pop)
                        if conn_key not in self._external_connections:
                            pconn = PopConnection(src_pop, trg_pop)
                            self._external_connections[conn_key] = pconn
                            unbuilt_connections.append(pconn)
                            self._all_connections.append(pconn)

                        #pop_edge = PopEdge(edge, prop_maps[edge.group_id], self)
                        self._external_connections[conn_key].add_edge(edge)

            for pedge in unbuilt_connections:
                pedge.build()

    def __get_params(self, node_params):
        pass

    def _preprocess_node_types(self, node_population):
        node_type_ids = np.unique(node_population.type_ids)
        # TODO: Verify all the node_type_ids are in the table
        node_types_table = node_population.types_table

        if 'dynamics_params' in node_types_table.columns and 'model_type' in node_types_table.columns:
            for nt_id in node_type_ids:
                node_type = node_types_table[nt_id]
                dynamics_params = node_type['dynamics_params']
                model_type = node_type['model_type']

                if model_type == 'biophysical':
                    params_dir = self.get_component('biophysical_neuron_models_dir')
                elif model_type == 'point_process':
                    params_dir = self.get_component('point_neuron_models_dir')
                elif model_type == 'point_soma':
                    params_dir = self.get_component('point_neuron_models_dir')
                elif model_type == 'population':
                    params_dir = self.get_component('population_models_dir')
                else:
                    # Not sure what to do in this case, throw Exception?
                    params_dir = self.get_component('custom_neuron_models')

                params_path = os.path.join(params_dir, dynamics_params)

                # see if we can load the dynamics_params as a dictionary. Otherwise just save the file path and let the
                # cell_model loader function handle the extension.
                try:
                    params_val = json.load(open(params_path, 'r'))
                    node_type['dynamics_params'] = params_val
                except Exception:
                    # TODO: Check dynamics_params before
                    self.io.log_exception('Could not find node dynamics_params file {}.'.format(params_path))

    def _add_edge(self, source_pop, target_pop, edge):
        pass

    def get_edges(self, source_network):
        return self._source_edges[source_network]

    def edges_table(self, target_network, source_network):
        pass

    def get_populations(self, network):
        return super(PopNetwork, self).get_nodes(network)

    def get_population(self, node_set, gid):
        return self._nodeid2pop_map[node_set][gid]

    def rebuild(self):
        pass

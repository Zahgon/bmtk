class SimNode(object):
    @property
    def node_id(self):
        raise NotImplementedError()

    @property
    def gid(self):
        raise NotImplementedError()


class NodePopulation(object):
    def __init__(self):
        self._has_internal_nodes = False
        self._has_virtual_nodes = False

    @property
    def name(self):
        raise NotImplementedError()

    @property
    def internal_nodes_only(self):
        pass

    @property
    def virtual_nodes_only(self):
        pass

    @property
    def mixed_nodes(self):
        pass

    def initialize(self, network):
        raise NotImplementedError()

    @classmethod
    def load(cls, **properties):
        raise NotImplementedError()

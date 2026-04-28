

class SSNNode:
    def __init__(self, population, node_id, gid, **node_properties):
        self.population = population
        self.node_id = node_id 
        self.gid = gid

        self.type = None
        self.input_offset = []
        self.scaling_coef = [] 
        self.exponent = []
        self.decay_const = []
        self.init_value = 0.0
        self.external_inputs = None
        self.node_properties = node_properties
        self._sonata_node = self.node_properties.get('node', {})

    def __contains__(self, property):
        pass

    def __getitem__(self, property):
        pass

    def get(self, property, default=None):
        if property in self:
            return self[property]
        else:
            return default

    def __repr__(self) -> str:
        pass

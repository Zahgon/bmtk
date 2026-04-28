from bmtk.simulator.pointnet.pyfunction_cache import add_synapse_model


def static_synapse(edge, source_node=None, target_node=None):
    pass


add_synapse_model(static_synapse, 'default', overwrite=False)
add_synapse_model(static_synapse, overwrite=False)
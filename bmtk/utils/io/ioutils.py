class BMTKWorldComm(object):
    def __init__(self):
        self._comm = None

    @property
    def comm(self):
        pass

    @comm.setter
    def comm(self, comm):
        pass

    @property
    def MPI_rank(self):
        pass

    @property
    def MPI_size(self):
        pass

    def barrier(self):
        if self.comm is not None:
            self.comm.Barrier()


bmtk_world_comm = BMTKWorldComm()


def set_world_comm(comm):
    # global bmtk_world_comm
    pass

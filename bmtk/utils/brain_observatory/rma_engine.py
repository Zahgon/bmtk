import pandas as pd
import time
import requests

from .utils import infer_column_types

try:
    from tqdm import tqdm
except ImportError:
    from .utils import FakeTqdm as tqdm



DEFAULT_TIMEOUT = 20 * 60  # seconds
DEFAULT_CHUNKSIZE = 1024 * 10  # bytes


class HttpEngine:
    def __init__(
        self, 
        scheme: str, 
        host: str, 
        timeout: float = DEFAULT_TIMEOUT, 
        chunksize: int = DEFAULT_CHUNKSIZE,
        **kwargs
    ):
        self.scheme = scheme
        self.host = host
        self.timeout = timeout
        self.chunksize = chunksize


    def stream(self, route):
        """ Makes an http request and returns an iterator over the response.

        Parameters
        ----------
        route :
            the http route (under this object's host) to request against.

        """
        pass

    def _build_url(self, route):
        pass



class RmaEngine(HttpEngine):
    def __init__(
        self, 
        scheme, 
        host, 
        rma_prefix: str = "api/v2/data", 
        rma_format: str = "json", 
        page_size: int = 5000, 
        **kwargs
    ):
        super(RmaEngine, self).__init__(scheme, host, **kwargs)
        self.rma_prefix = rma_prefix
        self.rma_format = rma_format
        self.page_size = page_size

    @property
    def format_query_string(self):
        pass

    def add_page_params(self, url, start, count=None):
        pass


    def get_rma(self, query: str):
        """ Makes a paging rma query

        Parameters
        ----------
        query : 
            The RMA query parameters

        """
        pass


    def get_rma_list(self, query):
        pass

    def get_rma_tabular(self, query, try_infer_dtypes=True):
        pass

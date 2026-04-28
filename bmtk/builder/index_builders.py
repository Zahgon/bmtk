import os
import numpy as np
import pandas as pd
import h5py
import logging


logger = logging.getLogger(__name__)

# MAX_EDGE_READS = 500000000
# MAX_EDGE_READS = 200000000


def _get_names(index_type):
    if index_type.lower() in ['target', 'target_id', 'target_node_id', 'target_node_ids']:
        col_to_index = 'target_node_id'
        index_grp_name = 'indices/target_to_source'
    elif index_type in ['source', 'source_id', 'source_node_id', 'source_node_ids']:
        col_to_index = 'source_node_id'
        index_grp_name = 'indices/source_to_target'
    elif index_type in ['edge_type', 'edge_type_id', 'edge_type_ids']:
        col_to_index = 'edge_type_id'
        index_grp_name = 'indices/edge_type_to_index'
    else:
        raise ValueError('Unknown edges parameter {}'.format(index_type))

    return col_to_index, index_grp_name


def remove_index(edges_file, edges_population):
    pass


def create_index_in_memory(edges_file, edges_population, index_type, force_rebuild=True, compression='gzip', **kwargs):
    col_to_index, index_grp_name = _get_names(index_type)

    with h5py.File(edges_file, mode='r+') as edges_h5:
        edges_pop_grp = edges_h5[edges_population]

        if index_grp_name in edges_pop_grp:
            # Remove existing index if it exists
            if not force_rebuild:
                logger.debug('create_index_in_memory> Edges index {} already exists, skipping.'.format(index_grp_name))
            else:
                logger.debug('create_index_in_memory> Removing existing index {}.'.format(index_grp_name))
                del edges_pop_grp[index_grp_name]

        index_grp = edges_pop_grp.create_group(index_grp_name)
        ids_array = np.array(edges_pop_grp[col_to_index][()])  # ids to be indexed
        total_edges = len(edges_pop_grp[col_to_index])

        if total_edges == 0:
            logger.warning('edges file {} does not contain any edges.'.format(edges_file))
            return

        # group together and save ids so contigous duplicates are represented using ranges, creating a range -> edge
        # index table.
        #  eg. [10 10 10 10 10 32 32 32 10 10 ...] ==> ... 10: [(0, 5), (8, 10)], 32: [(5, 8)], ...
        logger.debug('create_index_in_memory> Creating range_to_edge_id table')
        ids_diffs = np.diff(ids_array)
        ids_diffs_idx = ids_diffs.nonzero()[0]

        ranges_beg = np.concatenate(([0], ids_diffs_idx + 1))
        ranges_end = np.concatenate((ids_diffs_idx + 1, [total_edges]))
        id_idxs = np.concatenate(([0], ids_diffs_idx + 1))

        r2e_table_df = pd.DataFrame({
            'lu_ids': ids_array[id_idxs],
            'range_beg': ranges_beg,
            'range_end': ranges_end
        }).sort_values('lu_ids')

        index_grp.create_dataset('range_to_edge_id', data=r2e_table_df[['range_beg', 'range_end']].values,
                                 dtype='uint64', compression=compression) # np.uint64)

        # create a map to the range_to_edge_id dataset from id --> blocks ranges. The id value is implicitly equal to
        # the index
        # TODO: See if del r2e_table_df will significantly improve memory footprint?
        logger.debug('create_index_in_memory> Creating node_id_to_range table')
        ordered_ids = np.array(r2e_table_df['lu_ids'])
        ordered_ids_diffs = np.diff(ordered_ids).nonzero()[0]
        ordered_ids_beg = np.concatenate(([0], ordered_ids_diffs+1))
        ordered_ids_end = np.concatenate((ordered_ids_diffs+1, [len(r2e_table_df)]))
        id_idxs = np.concatenate(([0], ordered_ids_diffs+1))
        i2r_table_df = pd.DataFrame({
            'lu_ids': ordered_ids[id_idxs],
            'range_beg': ordered_ids_beg,
            'range_end': ordered_ids_end
        }).set_index('lu_ids')

        # There may be missing values in the id_cols table so fil them in
        i2r_table_df = i2r_table_df.reindex(pd.RangeIndex(i2r_table_df.index.max()+1), fill_value=0)

        index_grp.create_dataset('node_id_to_range', data=i2r_table_df[['range_beg', 'range_end']].values,
                                 dtype=np.uint64, compression=compression)


def create_index_on_disk(edges_file, edges_population, index_type, force_rebuild=False, cache_file=None,
                         max_edge_reads=200000000, **kwargs):
    pass

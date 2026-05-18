def get_block_size(cluster_size=None, deep_scan=False):
    if deep_scan and cluster_size:
        return cluster_size
    return 512
# ** here the logic is Scanner should not know filesystem internals
# where did the original code knew the filesize?
"""
Project node — the one unit of the family tree (parent/child).

Not the visual map. tree/ writes nodes; chat talks about nodes; this
package defines what one node is (`node.py`), and passes on the
tree-as-text walk from faculties/tree_text/tree_as_text.py. Node ids are
made in center/identity/, with every other id.
"""

from center.node.node import (
    Node,
    count_nodes,
    from_nested_labels,
    nodes_of,
    sibling_label_clash,
    structure_of,
    unique_sibling_label,
)
from faculties.tree_text.tree_as_text import (
    find_node,
    find_path,
    id_at_path,
    path_label,
    path_lines,
    tree_lines,
)

__all__ = [
    "Node",
    "count_nodes",
    "from_nested_labels",
    "sibling_label_clash",
    "unique_sibling_label",
    "structure_of",
    "nodes_of",
    "tree_lines",
    "find_path",
    "find_node",
    "path_label",
    "id_at_path",
    "path_lines",
]

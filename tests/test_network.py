from src.novacoin.network.node import Node


def test_node_starts_with_empty_peer_list():
    node = Node(node_id="node-1")

    assert node.node_id == "node-1"
    assert node.peers == []


def test_node_can_add_peer():
    node = Node(node_id="node-1")

    node.add_peer("node-2")

    assert node.peers == ["node-2"]


def test_node_does_not_duplicate_peer():
    node = Node(node_id="node-1")

    node.add_peer("node-2")
    node.add_peer("node-2")

    assert node.peers == ["node-2"]

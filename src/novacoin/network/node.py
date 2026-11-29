class Node:
    def __init__(self, node_id):
        self.node_id = node_id
        self.peers = []

    def add_peer(self, peer_id):
        if peer_id not in self.peers:
            self.peers.append(peer_id)

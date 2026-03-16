#!/usr/bin/env python3
"""Consistent hashing — ring with virtual nodes for load balancing."""
import hashlib, bisect

class ConsistentHash:
    def __init__(self, replicas=100):
        self.replicas=replicas;self.ring={};self.sorted_keys=[];self.nodes=set()
    def _hash(self,key):
        return int(hashlib.md5(key.encode()).hexdigest(),16)
    def add_node(self,node):
        self.nodes.add(node)
        for i in range(self.replicas):
            h=self._hash(f"{node}:{i}");self.ring[h]=node
            bisect.insort(self.sorted_keys,h)
    def remove_node(self,node):
        self.nodes.discard(node)
        for i in range(self.replicas):
            h=self._hash(f"{node}:{i}")
            del self.ring[h];self.sorted_keys.remove(h)
    def get_node(self,key):
        if not self.ring: return None
        h=self._hash(key);idx=bisect.bisect(self.sorted_keys,h)
        if idx==len(self.sorted_keys): idx=0
        return self.ring[self.sorted_keys[idx]]

def main():
    ch=ConsistentHash(50)
    for n in ["server1","server2","server3"]: ch.add_node(n)
    for key in ["user1","user2","user3","data1","data2"]:
        print(f"{key} -> {ch.get_node(key)}")

if __name__=="__main__":main()

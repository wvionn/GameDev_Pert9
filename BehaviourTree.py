class DataNPC:

    def __init__(self, health, inventory, enemy, ada_item ):
        self.health = health
        self.inventory = inventory
        self.enemy = enemy
        self.ada_item = ada_item

class ConditionNode:
    def __init__(self, kondisi):
        self.kondisi = kondisi
    
    def RunCondition(self, data_npc):
        if self.kondisi(data_npc):
            return("Success")
        else:
            return("Failure")

class ActionNode:
    def __init__(self, action):
        self.action = action
    
    def RunCondition(self, data_npc):
        print(self.action)
        return "Success"
    

class Sequence:
    def __init__(self, children):
        self.children = children

    def RunCondition(self, data_npc):    
        for child in self.children:
            status = child.RunCondition(data_npc)
            if status != "Success":
                return status
        return "Success"

class Selector:
    def __init__(self, children):
        self.children = children

    def RunCondition(self, data_npc):
        for child in self.children:
            status = child.RunCondition(data_npc)
            if status != "Failure":
                return status
        return "Failure"

def cek_ada_item(data_npc):
    if data_npc.ada_item:
        return(True)
    else:
        return(False)

def cek_muatan_tas(data_npc):
    if data_npc.inventory < 10:
        return(True)
    else:
        return(False)

def cek_ada_musuh(data_npc):
    if data_npc.enemy:
        return(True)
    else:
        return(False)

def cek_health_rendah(data_npc):
    if data_npc.health < 10:
        return(True)
    else:
        return(False)
    

node_bertahan = Sequence([
    ConditionNode(cek_health_rendah),
    ActionNode("defense")
])       

node_melawan = Sequence([
    ConditionNode(cek_ada_musuh),
    ActionNode("fight")
])       

node_ambil_item = Sequence([
    ConditionNode(cek_ada_item),
    ConditionNode(cek_muatan_tas),
    ActionNode("take")
])       

node_taro_kembali_item = Sequence([
    ConditionNode(cek_ada_item),
    ActionNode("put back")
])

node_default = Sequence([
    ActionNode("exploration")
])

root = Selector([
    node_bertahan,
    node_melawan,
    node_ambil_item,
    node_taro_kembali_item,
    node_default,
])

uji_NPC1 = [
    DataNPC(50, 2, False, False),
    DataNPC(50, 2, False, True),
    DataNPC(50, 10, False, True),
    DataNPC(50, 10, True, True),
    DataNPC(5, 10, True, False),
]


for NPC1 in uji_NPC1:
    root.RunCondition(NPC1)


    
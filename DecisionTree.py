class DataNPC:

    def __init__(self, health, inventory, enemy, ada_item ):
        self.health = health
        self.inventory = inventory
        self.enemy = enemy
        self.ada_item = ada_item
    
class ActionNode:
    def __init__(self, action):
        self.action = action
    
    def evaluasi(self, data_npc):
        return(self.action)

class DecisionNode:
    def __init__(self, kondisi, cabang_true, cabang_false):
        self.kondisi = kondisi
        self.cabang_true = cabang_true
        self.cabang_false = cabang_false

    def evaluasi(self, data_npc):
        if self.kondisi(data_npc):
            return(self.cabang_true.evaluasi(data_npc))
        else:
            return(self.cabang_false.evaluasi(data_npc))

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
    
action_bertahan = ActionNode("defense")
action_lawan_musuh = ActionNode("fight")
action_ambil_item = ActionNode("take")
action_taro_kembali_item = ActionNode("put back")
action_default = ActionNode("exploration")


node_cek_tas = DecisionNode(cek_muatan_tas, action_ambil_item, action_taro_kembali_item)
node_cek_item = DecisionNode(cek_ada_item, node_cek_tas, action_default)
node_cek_musuh = DecisionNode(cek_ada_musuh, action_lawan_musuh, node_cek_item)
node_cek_darah = DecisionNode(cek_health_rendah, action_bertahan, node_cek_musuh)


uji_NPC1 = [
    DataNPC(50, 2, False, False),
    DataNPC(50, 2, False, True),
    DataNPC(50, 10, True, False),
    DataNPC(50, 10, True, True),
    DataNPC(5, 10, True, False),
]

for NPC1 in uji_NPC1:
    print(node_cek_darah.evaluasi(NPC1))





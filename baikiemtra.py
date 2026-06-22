from abc import ABC, abstractmethod 

class BaseCharacter(ABC):
    def __init__(self, hp):
        self.__base_hp = hp 


@property
def base_hp (self):
    return self.__base_hp

@abstractmethod
def attack_enemy(self):
    pass

def __add__ (self, other):
    return int(self.__base_hp + other.__base_hp)


class MagicalStance:
    def attack_enemy(self):
        return 150.0

class Warrior(BaseCharacter):
    def __init__(self, hp, strength):
        super().__init__(hp)
        self.strength = strength

    def attack_enemy(self):
        return float(self.strength * 2.5)

class Spellblade (Warrior, MagicalStance):
    def __init__(self, hp, strength):
        super().__init__(self, hp, strength)

    def attack_enemy(self):
        physical_dmg = Warrior.attack_enemy(self)
        magical_dmg = MagicalStance.attack_enemy(self)
        return physical_dmg + magical_dmg  
    

class VolcanoZone:
    def activate_buff(self, character):
        print("[Volcano Zone Effect]: Sức nóng dung nham kích hoạt! Gia tăng +20% sát thương cho Warrior!")

    def apply_battleground_effect(environment, character):
        environment.activate_buff(character)


def main():
    current_hero = None
    while True:
        print("====== RPG GAME CORE MENU ======")
        print("1. Khởi tạo Ma kiếm sĩ Spellblade & Xem cấu trúc MRO")
        print("2. Ra lệnh tấn công và kích hoạt chiến trường (Duck Typing)")
        print("3. Thoát Game!!!")
        choice = input("Chọn chức năng (1-3): ")

        match choice:
            case "1":
                print("\n--- KHỞI TẠO MA KIẾM SĨ SPELLBLADE ---")
                hp = int(input("Nhập lượng máu cơ bản (HP): "))
                strength = int(input("Nhập chỉ số sức mạnh (Strength): "))

                current_hero = Spellblade(hp, strength)
                print("\n[Thành công]: Khởi tạo nhân vật Spellblade thành công!")
                
                mro_classes = [cls.__name__ for cls in Spellblade.__mro__ if cls.__name__ not in ['ABC', 'object']]
                mro_string = " -> ".join(mro_classes)
                print(f"[MRO Architecture]: {mro_string}")
                
                total_hp = current_hero + current_hero
                print(f"[Overloading __add__]: Tổng HP tích lũy khi gộp đội hình: {total_hp}")
            case "2":
                print()
            case "3":
                print("Thoát Game!!!")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng nhập lại!!!")

if __name__ == "__main__":
    main()
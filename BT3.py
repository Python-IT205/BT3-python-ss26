from abc import ABC, abstractmethod

# ==========================================
# 3. THIẾT KẾ CÁC LỚP ĐỐI TƯỢNG (CLASS DESIGN)
# ==========================================

class Champion(ABC):
    """
    Lớp cơ sở trừu tượng làm khuôn mẫu cho toàn bộ quân cờ trong Rikkei RPG.
    """
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int):
        self.champion_id = champion_id
        self.name = name
        
        # Bẫy 2: Xử lý chỉ số âm hoặc bằng 0
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self) -> float:
        """Tính lượng sát thương kỹ năng đặc thù của từng hệ tộc."""
        pass

    def get_combat_power(self) -> float:
        """Tính điểm chiến lực tổng hợp của quân cờ: HP + (Sát thương kỹ năng * 1.5)"""
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        """Nạp chồng toán tử + để cộng dồn điểm chiến lực."""
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        elif isinstance(other, (int, float)):
            return self.get_combat_power() + other
        return NotImplemented

    def __radd__(self, other):
        """Hỗ trợ cộng dồn từ bên phải (phục vụ việc chạy hàm sum() bắt đầu từ số 0)."""
        return self.__add__(other)

    def __gt__(self, other):
        """Nạp chồng toán tử > để so sánh điểm chiến lực giữa 2 quân cờ."""
        if not isinstance(other, Champion):
            return NotImplemented
        return self.get_combat_power() > other.get_combat_power()


class Warrior(Champion):
    """Lớp con Chiến binh - chuyên cận chiến và tạo giáp."""
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int, shield_bonus: int):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus if shield_bonus >= 0 else 0

    def calculate_skill_damage(self) -> float:
        return self.base_atk * 2 + self.shield_bonus


class Mage(Champion):
    """Lớp con Pháp sư - chuyên bùng nổ sát thương phép thuật."""
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int, ability_power: float):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power if ability_power > 0 else 1.0

    def calculate_skill_damage(self) -> float:
        return self.base_atk * self.ability_power


# ==========================================
# 4. HỆ THỐNG QUẢN LÝ NGHIỆP VỤ (MANAGER)
# ==========================================

class AutoBattlerManager:
    def __init__(self):
        # Khởi tạo bể tướng ban đầu với ít nhất 3 tướng mẫu
        self.champion_pool = {
            "WAR01": Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
            "WAR02": Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
            "MAG01": Mage("MAG01", "Rikkei Wizard", 800, 500, 1.5)
        }

    def show_champion_pool(self):
        """Chức năng 1: Hiển thị bể tướng hiện có"""
        print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
        print(f"{'Mã':<8} | {'Tên tướng':<18} | {'Hệ':<8} | {'HP':<5} | {'ATK':<5} | {'Chỉ số riêng':<15} | {'Chiến lực':<10}")
        print("-" * 85)
        for c in self.champion_pool.values():
            system_type = "Warrior" if isinstance(c, Warrior) else "Mage"
            unique_stat = f"Armor: {c.shield_bonus}" if isinstance(c, Warrior) else f"AP: {c.ability_power}"
            print(f"{c.champion_id:<8} | {c.name:<18} | {system_type:<8} | {c.base_hp:<5} | {c.base_atk:<5} | {unique_stat:<15} | {c.get_combat_power():<10.0f}")
        print("-" * 85)

    def add_new_champion(self):
        """Chức năng 2: Thêm quân cờ mới"""
        print("\n--- TẠO TƯỚNG MỚI ---")
        print("Chọn hệ tướng: 1 - Warrior | 2 - Mage")
        choice = input("Lựa chọn của bạn: ").strip()
        
        if choice not in ["1", "2"]:
            print("❌ Lựa chọn hệ tướng không hợp lệ!")
            return

        c_id = input("Nhập mã tướng: ").strip().upper()
        
        # Bẫy 4: Kiểm tra trùng mã tướng
        if c_id in self.champion_pool:
            print(f"❌ Lỗi: Mã tướng [{c_id}] đã tồn tại trong hệ thống!")
            return

        name = input("Nhập tên tướng: ").strip()
        
        try:
            hp = int(input("Nhập HP: "))
            atk = int(input("Nhập ATK: "))
            
            if choice == "1":
                armor = int(input("Nhập Armor (Shield Bonus): "))
                new_champ = Warrior(c_id, name, hp, atk, armor)
                sys_name = "Warrior"
            else:
                ap = float(input("Nhập hệ số phép thuật (Ability Power): "))
                new_champ = Mage(c_id, name, hp, atk, ap)
                sys_name = "Mage"
                
            self.champion_pool[c_id] = new_champ
            print(f"\n✅ Thêm tướng {sys_name} thành công!")
            print(f"Mã: {new_champ.champion_id} | Tên: {new_champ.name} | Chiến lực: {new_champ.get_combat_power():.0f}")
            
        except ValueError:
            print("❌ Lỗi dữ liệu: Vui lòng nhập đúng định dạng số cho các chỉ số!")

    def compare_champions(self):
        """Chức năng 3: So sánh sức mạnh 2 quân cờ"""
        print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")
        id1 = input("Nhập mã tướng thứ nhất: ").strip().upper()
        id2 = input("Nhập mã tướng thứ hai: ").strip().upper()

        # Bẫy 3: Kiểm tra mã tướng tồn tại
        if id1 not in self.champion_pool or id2 not in self.champion_pool:
            print("❌ Thao tác thất bại: Một hoặc cả hai mã tướng không tồn tại trong bể tướng!")
            return

        c1 = self.champion_pool[id1]
        c2 = self.champion_pool[id2]

        type1 = "Warrior" if isinstance(c1, Warrior) else "Mage"
        type2 = "Warrior" if isinstance(c2, Warrior) else "Mage"

        print("\nThông tin so sánh:")
        print(f"{c1.champion_id} - {c1.name} | Hệ: {type1:<7} | Chiến lực: {c1.get_combat_power():.0f}")
        print(f"{c2.champion_id} - {c2.name} | Hệ: {type2:<7} | Chiến lực: {c2.get_combat_power():.0f}")

        # Sử dụng nạp chồng toán tử > để so sánh
        if c1 > c2:
            print(f"👉 Kết quả: {c1.champion_id} - {c1.name} mạnh hơn {c2.champion_id} - {c2.name}.")
        elif c2 > c1:
            print(f"👉 Kết quả: {c2.champion_id} - {c2.name} mạnh hơn {c1.champion_id} - {c1.name}.")
        else:
            print(f"👉 Kết quả: Hai quân cờ cân tài cân sức (Chiến lực bằng nhau).")

    def calculate_team_power(self):
        """Chức năng 4: Tính tổng chiến lực Đội Hình Ra Sân"""
        print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH RA SÂN ---")
        raw_input = input("Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ")
        
        # Tách chuỗi và làm sạch khoảng trắng
        selected_ids = [idx.strip().upper() for idx in raw_input.split(",") if idx.strip()]
        
        if not selected_ids:
            print("❌ Đội hình trống!")
            return

        team_champions = []
        print("\nDanh sách đội hình:")
        count = 1
        
        for c_id in selected_ids:
            # Bẫy 3: Nếu mã tướng không hợp lệ, bỏ qua và tiếp tục chạy
            if c_id not in self.champion_pool:
                print(f"⚠️ Mã tướng [{c_id}] không hợp lệ, bỏ qua!")
                continue
            
            champ = self.champion_pool[c_id]
            print(f"{count}. {champ.champion_id} - {champ.name} | Chiến lực: {champ.get_combat_power():.0f}")
            team_champions.append(champ)
            count += 1

        if not team_champions:
            print("❌ Không có quân cờ hợp lệ nào trong đội hình để tính toán.")
            return

        # Sử dụng toán tử + đã nạp chồng thông qua hàm sum() mặc định của Python
        total_power = sum(team_champions)
        print(f"🔥 Tổng chiến lực đội hình: {total_power:.0f}")


# ==========================================
# VÒNG LẶP ĐIỀU KHIỂN CHƯƠNG TRÌNH CHÍNH
# ==========================================

def main():
    manager = AutoBattlerManager()
    
    # Bẫy 1: Thử nghiệm khởi tạo trực tiếp lớp trừu tượng (Đảm bảo tính an toàn hệ thống)
    try:
        # Dòng code này sẽ luôn văng lỗi TypeError vì Champion là lớp trừu tượng
        abstract_test = Champion("TEST", "Ghost", 100, 10)
    except TypeError:
        # Hệ thống đã chặn thành công việc tạo tướng không có hệ tộc
        pass

    while True:
        print("\n================ RIKKEI RPG - AUTO-BATTLER ================")
        print("1. Hiển thị bể tướng hiện có")
        print("2. Thêm quân cờ mới")
        print("3. So sánh sức mạnh 2 quân cờ")
        print("4. Tính tổng chiến lực Đội Hình Ra Sân")
        print("5. Thoát chương trình")
        print("===========================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            manager.show_champion_pool()
        elif choice == "2":
            manager.add_new_champion()
        elif choice == "3":
            manager.compare_champions()
        elif choice == "4":
            manager.calculate_team_power()
        elif choice == "5":
            print("\nCảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
            break
        else:
            print("❌ Lựa chọn sai mục chức năng, vui lòng nhập lại từ 1 đến 5!")

if __name__ == "__main__":
    main()
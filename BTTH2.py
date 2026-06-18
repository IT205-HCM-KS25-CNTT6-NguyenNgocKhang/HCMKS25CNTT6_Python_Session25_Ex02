class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5
    def __init__(self, email):
        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []

    @property
    def password(self):
        return "********"

    @password.setter
    def password(self, new_password : str):
        if len(new_password) < 6:
            raise ValueError("Password is too short")
        
        self.__password = new_password
    
    @property 
    def plan(self):
        return self.__plan
    
    @staticmethod
    def validate_email(email : str):
        if ("@" in email) and ("." in email):
            return True
        else:
            return False
    
    @classmethod
    def update_max_profiles(cls, new_limit):
        cls.max_profiles = new_limit

    def add_profile(self, profile_name):
        if not profile_name.strip():
            print("Tên Profile không được bỏ trống.")
            return
        
        if len(self.profiles) >= self.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này.")
            return
        
        self.profiles.append(profile_name)
        print("Thêm Profile thành công")

    def upgrade_plan(self, new_plan):
        valid_plans = ["Basic", "Standard", "Premium"]

        if new_plan not in valid_plans:
            print("Gói cước không hợp lệ.")
            return

        self.__plan = new_plan
        print(f"Gói cước hiện tại: {self.__plan}")

    def display_info(self):
        print("\n========== ACCOUNT INFO ==========")
        print(f"Platform : {NetflixAccount.platform_name}")
        print(f"Email    : {self.email}")
        print(f"Password : {self.password}")
        print(f"Plan     : {self.plan}")

        if self.profiles:
            print("Profiles :")
            for index, profile in enumerate(self.profiles, start=1):
                print(f"  {index}. {profile}")
        else:
            print("Profiles : None")

        print("==============================")

def menu():
    print(""" 
===== NETFLIX ACCOUNT MANAGER =====
1. Đăng ký tài khoản mới
2. Xem thông tin tài khoản
3. Thêm người xem
4. Nâng cấp gói cước
5. Cập nhật chính sách Netflix
6. Thoát chương trình
===================================
 """)

def main():
    current_account = None

    while True:
        menu()
        choice = input("Chọn chức năng (1-6): ")

        match choice:
            case "1":
                while True:
                    email_input = input("Nhập vào email: ")
                    if not email_input:
                        print("Email không được bỏ trống!")
                        continue

                    if not NetflixAccount.validate_email(email_input):
                        print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'.")
                        continue

                    break

                account = NetflixAccount(email_input)

                while True:
                    password_input = input("Enter password: ")

                    try:
                        account.password = password_input
                        break

                    except ValueError as e:
                        print(e)

                current_account = account
                print("Đăng ký tài khoản thành công!")

            case "2":
                if current_account is None:
                    print("Vui lòng đăng ký tài khoản trước (Chức năng 1).")
                    continue

                current_account.display_info()
            case "3":
                if current_account is None:
                    print("Vui lòng đăng ký tài khoản trước (Chức năng 1).")
                    continue

                profile_name = input("Profile name: ")
                current_account.add_profile(profile_name)
            case "4":
                if current_account is None:
                    print("Vui lòng đăng ký tài khoản trước (Chức năng 1).")
                    continue

                print("""
Available Plans
---------------
1. Basic
2. Standard
3. Premium
                """)

                plan_choice = input("Choose plan: ")

                plans = {
                    "1": "Basic",
                    "2": "Standard",
                    "3": "Premium"
                }

                if plan_choice not in plans:
                    print("Lựa chọn không hợp lệ.")
                    continue

                current_account.upgrade_plan(plans[plan_choice])
            case "5":
                try:
                    new_limit = int(input("New maximum profiles: "))

                    if new_limit <= 0:
                        print("Giới hạn phải lớn hơn 0.")
                        continue

                    NetflixAccount.update_max_profiles(new_limit)

                    print(
                        f"Đã cập nhật giới hạn Profile toàn hệ thống thành {NetflixAccount.max_profiles}"
                    )

                except ValueError:
                    print("Vui lòng nhập một số nguyên hợp lệ.")

            case "6":
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()
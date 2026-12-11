from manajemen_data import ManajemenKegiatan
from menu import Menu
 
 
def main():
    manajemen = ManajemenKegiatan()
    menu = Menu(manajemen)
    menu.jalankan()
 
 
if __name__ == "__main__":
    main()
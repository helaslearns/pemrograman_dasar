class Dosen:
  def __init__(self, nama, nidn, mata_kuliah):
    self.nama = nama
    self.nidn = nidn
    self.mata_kuliah = mata_kuliah
  
  def __str__(self):
    print(f'Nama: {self.nama}')
    print(f'NIDN: {self.nidn}')
    print(f'Mata Kuliah: {self.mata_kuliah}')
    print()    

  def info(self):
    self.__str__()

  def updateMK(self, new):
    self.mata_kuliah = new


def main():
  d1 = Dosen("Helas", "629732", "Teori Komputasi") 
  d2 = Dosen("Nice", "629733", "Teori Automata")  
  d3 = Dosen("Nuve", "629734", "Teori Kompleksitas") 
  
  d1.info()
  d2.info()  
  d3.info()  

  d3.updateMK("Statistika")

  d1.info()  
  d2.info()  
  d3.info()

if __name__=="__main__":
  main()   	

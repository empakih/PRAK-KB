# Import library
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# Menyiapkan himpunan fuzzy
suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')
kipas = ctrl.Consequent(np.arange(0, 101, 1), 'kipas')

# Himpunan fuzzy suhu
suhu['Dingin'] = fuzz.trimf(suhu.universe, [0, 0, 20])
suhu['Normal'] = fuzz.trimf(suhu.universe, [15, 25, 35])
suhu['Panas'] = fuzz.trimf(suhu.universe, [30, 40, 40])

# Himpunan fuzzy kelembapan
kelembapan['Rendah'] = fuzz.trimf(kelembapan.universe, [0, 0, 40])
kelembapan['Sedang'] = fuzz.trimf(kelembapan.universe, [30, 50, 70])
kelembapan['Tinggi'] = fuzz.trimf(kelembapan.universe, [60, 100, 100])

# Himpunan fuzzy kecepatan kipas
kipas['Lambat'] = fuzz.trimf(kipas.universe, [0, 0, 40])
kipas['Sedang'] = fuzz.trimf(kipas.universe, [30, 50, 70])
kipas['Cepat'] = fuzz.trimf(kipas.universe, [60, 100, 100])

# Menampilkan grafik himpunan fuzzy
suhu.view()
kelembapan.view()
kipas.view()

# Aturan fuzzy
aturan1 = ctrl.Rule(suhu['Dingin'] & kelembapan['Rendah'], kipas['Lambat'])
aturan2 = ctrl.Rule(suhu['Normal'] & kelembapan['Sedang'], kipas['Sedang'])
aturan3 = ctrl.Rule(suhu['Panas'] | kelembapan['Tinggi'], kipas['Cepat'])
aturan4 = ctrl.Rule(suhu['Panas'] & kelembapan['Rendah'], kipas['Sedang'])
aturan5 = ctrl.Rule(suhu['Normal'] & kelembapan['Tinggi'], kipas['Cepat'])

# Membuat inference engine dan sistem fuzzy
engine = ctrl.ControlSystem([aturan1, aturan2, aturan3, aturan4, aturan5])
system = ctrl.ControlSystemSimulation(engine)

# Input nilai
system.input['suhu'] = 32
system.input['kelembapan'] = 75

# Melakukan perhitungan fuzzy
system.compute()

# Menampilkan hasil
print("Kecepatan kipas:", system.output['kipas'])

# Menampilkan grafik hasil output
kipas.view(sim=system)

input("Tekan ENTER untuk keluar...")
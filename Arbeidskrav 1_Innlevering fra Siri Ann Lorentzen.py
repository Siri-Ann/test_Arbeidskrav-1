# -*- coding: utf-8 -*-
"""
Created on Wed Sep 24 00:20:50 2025
innlevering av Arbeidskrav 1
Siri Ann Lorentzen
@author: siri_ann_lorentzen@yahoo.com
Sist oppdatert: 24.09.25
"""

"""
Oppgaven går ut på å sammenlikne årlige kostnader ved elbil sammenliknet med bensinbil.
Det antas at det kjøres like mange km på elbil og på bensinbil. Det antas at kjørelengden er 15000km.
"""

Feb = 5000  # Pris på forsikning av elbil [kr/år]
Fbb = 7500  # Pris på forsikring av bensinbil [kr/år]
Trf = 8.38   # Pris Trafikkforsikringsavgift for elbil og bensinbil [kr/dag]
Deb = 0.2 *2.00 # Pris for drivstofforbruk elbil [(kWh/km) *( kr/kWh) =(kr/km)]. 
Dbb = 1.0  # Pris for drivstofforbruk bensinbil [kr/km]
Beb = 0.1  # Bomavgift for elbil [kr/km]
Bbb = 0.3  # Bomavgift for bensinbil [kr/km]
KL = 15000  # Kjørelengden [km]

"""
Regner først ut årlige kostnader for elbil.
"""
Keb = Feb + Trf + (Deb*KL) + (Beb * KL)  # Årlig kostnad for elbil [kr/år]
print('Keb =', Keb)

"""
Regner deretter ut årlie kostnader for bensinbil
"""
Kbb = Fbb + Trf + (Dbb * KL) +(Bbb * KL)  # Årlig kostnad for bensinbil [kr/år]
print('Kbb =', Kbb)
"""
Ser at bensinbil er dyrere enn elbil per år. Regner først ut hvor mye dyrere bensinbil er enn elbil i året [kr] og deretter i prosent.
"""

Diff = Kbb - Keb
print('Diff = ', Diff) #  Besparelse med å velge elbil femfor bensinbil [ kr/år]

Pr = (Keb * 100)/Kbb
print('Pr = ', Pr) # Besparelse ved å velge elbil fremfor bensinbil [%]





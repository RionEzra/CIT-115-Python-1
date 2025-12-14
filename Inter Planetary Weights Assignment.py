#calculate a user's weight on different planets based on surface gravity factors.
#named constants for planet surface gravity factors
GRAVITY_MERCURY = 0.38 
GRAVITY_VENUS = 0.91
GRAVITY_MOON = 0.165
GRAVITY_MARS = 0.38
GRAVITY_JUPITER = 2.34
GRAVITY_SATURN = 0.93
GRAVITY_URANUS = 0.92
GRAVITY_NEPTUNE = 1.12
GRAVITY_PLUTO = 0.066

#ask user for name and earth weight
sName = input("Enter your name: ")
sEarthWeight = input("Enter your Earth Weight: ")
fEarthWeight = float(sEarthWeight)

#calculate user weight for each planet
fMercuryWeight = fEarthWeight * GRAVITY_MERCURY
fVenusWeight = fEarthWeight * GRAVITY_VENUS
fMoonWeight = fEarthWeight * GRAVITY_MOON
fMarsWeight = fEarthWeight * GRAVITY_MARS
fJupiterWeight = fEarthWeight * GRAVITY_JUPITER
fSaturnWeight = fEarthWeight * GRAVITY_SATURN
fUranusWeight = fEarthWeight * GRAVITY_URANUS
fNeptuneWeight = fEarthWeight * GRAVITY_NEPTUNE
fPlutoWeight = fEarthWeight * GRAVITY_PLUTO

#outputs
print(sName + ", here is what you would weigh on our Solar System's planets:")
print (f'Weight on Mercury:               {fMercuryWeight:>10.2f}')
print (f'Weight on Venus:                 {fVenusWeight:>10.2f}')
print (f'Weight on our Moon:              {fMoonWeight:>10.2f}')
print (f'Weight on Mars:                  {fMarsWeight:>10.2f}')
print (f'Weight on Jupiter:               {fJupiterWeight:>10.2f}')
print (f'Weight on Saturn:                {fSaturnWeight:>10.2f}')
print (f'Weight on Uranus:                {fUranusWeight:>10.2f}')
print (f'Weight on Neptune:               {fNeptuneWeight:>10.2f}')
print (f'Weight on Pluto:                 {fPlutoWeight:>10.2f}')

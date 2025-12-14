#float input
def getFloatInput(sPrompt):
    while True:
        try:
            fValue = float(input(sPrompt + ": "))
            if fValue <= 0:
                print("Error value must be positive and not zero.")
                continue
            return fValue
        except:
            print("Enter a numeric value.")
            continue

#calculations
def getGallonsOfPaint(fSqFt, fFeetPerGallon):
   
    fGallonsNeeded = fSqFt / fFeetPerGallon
    iGallons = int(fGallonsNeeded)
    if fGallonsNeeded > iGallons:
        iGallons += 1
    return iGallons

def getLaborHours(fLaborHoursPerGallon, iTotalGallons):
    return fLaborHoursPerGallon * iTotalGallons

def getLaborCost(fLaborHours, fLaborChargePerHour):
    return fLaborHours * fLaborChargePerHour

def getPaintCost(iTotalGallons, fPaintPrice):
    return iTotalGallons * fPaintPrice

def getSalesTax(sState):
    sState = sState.upper()
    if sState == "CT":
        return 0.06
    elif sState == "MA":
        return 0.0625
    elif sState == "ME":
        return 0.085
    elif sState == "NH":
        return 0.0
    elif sState == "RI":
        return 0.07
    elif sState == "VT":
        return 0.06
    else:
        return 0.0

def showCostEstimate(iGallons, fLaborHours, fLaborCost,
                     fPaintCost, fTaxAmount, fTotal, sLastName):
    print(f"Gallons of paint: {iGallons}")
    print(f"Hours of labor: {fLaborHours:.2f}")
    print(f"Labor charges: ${fLaborCost:.2f}")
    print(f"Paint charges: ${fPaintCost:.2f}")
    print(f"Tax: ${fTaxAmount:.2f}")
    print(f"Total cost: ${fTotal:.2f}")

    sFileName = sLastName + "_PaintJobOutput.txt"
    with open(sFileName, "w") as f:
        f.write(f"Gallons of paint: {iGallons}\n")
        f.write(f"Hours of labor: {fLaborHours:.2f}\n")
        f.write(f"Labor charges: ${fLaborCost:.2f}\n")
        f.write(f"Paint charges: ${fPaintCost:.2f}\n")
        f.write(f"Tax: ${fTaxAmount:.2f}\n")
        f.write(f"Total cost: ${fTotal:.2f}\n")
    print(f"Output file created: {sFileName}")

def main():
    fSqFt = getFloatInput("Enter wall space in square feet")
    fPaintPrice = getFloatInput("Enter paint price per gallon")
    fFeetPerGallon = getFloatInput("Enter Feet per Gallon")
    fLaborHoursPerGallon = getFloatInput("How many Labor Hours per Gallon")
    fLaborChargePerHour = getFloatInput("Labor Charge per Hour")
    sState = input("State job is in: ")
    sLastName = input("Customer Last Name: ")

    iGallons = getGallonsOfPaint(fSqFt, fFeetPerGallon)
    fLaborHours = getLaborHours(fLaborHoursPerGallon, iGallons)
    fLaborCost = getLaborCost(fLaborHours, fLaborChargePerHour)
    fPaintCost = getPaintCost(iGallons, fPaintPrice)
    fTaxRate = getSalesTax(sState)
    fSubTotal = fLaborCost + fPaintCost
    fTaxAmount = fSubTotal * fTaxRate
    fTotal = fSubTotal + fTaxAmount

    showCostEstimate(iGallons, fLaborHours, fLaborCost,
                     fPaintCost, fTaxAmount, fTotal, sLastName)

if __name__ == "__main__":
    main()

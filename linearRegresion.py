import math

def readData():
	lines = 0
	with open("data.csv") as f:
		lines = len(f.readlines())
	data = [[0, 0] for _ in range(lines - 1)]
	with open("data.csv") as file:
		file.readline()
		x = 0;
		for line in file:
			vals = line.split(",")
			data[x][0] = float(vals[0])
			data[x][1] = float(vals[1].strip())
			# data[x][0] /= 1000
			# data[x][1] /= 1000
			x+=1;
	return data


def sumatoryTheta0(data, Theta0, Theta1):
	total = 0;
	m = 0;
	for x in data:
		estim = Theta0 + (x[0] * Theta1)
		total += (estim - x[1])
		m += 1 
	total = total/m
	return total


# tmpθ0 = learningRate * 1/m Sum[m-1, i=0](estimatePrice(mileage[i]) - price[i]))
# estimatePrice = θ0 + (θ1 ∗ mileage)
def defineTmpTheta0(learningRate, data, Theta0, Theta1):
	return learningRate * sumatoryTheta0(data, Theta0, Theta1)


def sumatoryTheta1(data, Theta0, Theta1):
	total = 0
	m = 0
	for x in data:
		estim = Theta0 + (x[0] * Theta1)
		total += ((estim - x[1]) * x[0])
		m += 1 
	total = total/m
	return total


def RMSE(data, Theta0, Theta1):
	total = 0
	m = 0
	for x in data:
		estim = Theta0 + (x[0] * Theta1)
		error = x[1] - estim
		error *= error
		total += error
		m += 1
	total /= m
	total = math.sqrt(total)
	return total

#tmpθ1 = learningRate * 1/m Sum[m-1, i=0](estimatePrice(mileage[i]) − price[i]) ∗ mileage[i]
def defineTmpTheta1(learningRate, data, Theta0, Theta1):
	return learningRate * sumatoryTheta1(data, Theta0, Theta1)

data = readData()
learningRate = 6e-11
tmpTheta0 = 0
tmpTheta1 = 0
Theta0 = 0
Theta1 = 0
for x in range(500):
	tmpTheta0 = defineTmpTheta0(learningRate, data, Theta0, Theta1)
	tmpTheta1 = defineTmpTheta1(learningRate, data, Theta0, Theta1)
	tmpRMSE = RMSE(data, Theta0, Theta1)
	Theta0 -= tmpTheta0
	Theta1 -= tmpTheta1
	print("Theta0 = ", Theta0, " And Theta1 = ", Theta1, "And RMSE: ", tmpRMSE)

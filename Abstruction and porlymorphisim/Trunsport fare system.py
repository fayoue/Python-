# i. Create a parent class named Vehicle
class Vehicle:

  # ii. Define a method named calculateFare()
  def calculateFare(self, distance):
    pass


# iii. Create a class named Bus that implements calculateFare()
class Bus(Vehicle):

  def calculateFare(self, distance):
    return distance * 40


# iv. Create a class named Taxi that implements calculateFare()
class Taxi(Vehicle):

  def calculateFare(self, distance):
    return distance * 1000


# v. Create one Bus object and one Taxi object
bus = Bus()
taxi = Taxi()

# vi. Pass a distance of 10 kilometres to both objects
distance = 50
bus_fare = bus.calculateFare(distance)
taxi_fare = taxi.calculateFare(distance)

# vii. Display the calculated fare for each vehicle
print(f"Bus Fare for {distance} km: {bus_fare}")
print(f"Taxi Fare for {distance} km: {taxi_fare}")

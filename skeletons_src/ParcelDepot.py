# Practice skeleton program PD: "Parcel Depot" - written for this revision site (not AQA material).
# Python 3. A day at a parcel depot is simulated in time steps. Parcels arrive, wait in a queue at the loading
# bay, and are loaded onto vans. Each van is loaded like a stack: the last parcel loaded is the first delivered.
import random

QUEUE_CAPACITY = 8
VAN_CAPACITY = 5
NUMBER_OF_VANS = 2


class Parcel:
    NextNumber = 1

    def __init__(self, Weight, Express):
        self.ParcelID = "P" + str(Parcel.NextNumber).zfill(3)
        Parcel.NextNumber += 1
        self.Weight = Weight
        self.Express = Express

    def GetDescription(self):
        Description = self.ParcelID + " (" + str(self.Weight) + " kg"
        if self.Express:
            Description += ", express"
        return Description + ")"


class ParcelQueue:
    def __init__(self, Capacity):
        self.__Items = [None] * Capacity
        self.__Front = 0
        self.__Rear = -1
        self.__Size = 0
        self.__Capacity = Capacity

    def IsEmpty(self):
        return self.__Size == 0

    def IsFull(self):
        return self.__Size == self.__Capacity

    def Enqueue(self, Item):
        if self.IsFull():
            return False
        self.__Rear = (self.__Rear + 1) % self.__Capacity
        self.__Items[self.__Rear] = Item
        self.__Size += 1
        return True

    def Dequeue(self):
        if self.IsEmpty():
            return None
        Item = self.__Items[self.__Front]
        self.__Front = (self.__Front + 1) % self.__Capacity
        self.__Size -= 1
        return Item

    def GetSize(self):
        return self.__Size


class Van:
    def __init__(self, VanName, Capacity):
        self.__VanName = VanName
        self.__Capacity = Capacity
        self.__Load = []
        self.__TotalWeight = 0
        self.__Delivered = 0

    def GetName(self):
        return self.__VanName

    def CanLoad(self, NewParcel):
        return len(self.__Load) < self.__Capacity and self.__TotalWeight + NewParcel.Weight <= 60

    def LoadParcel(self, NewParcel):
        self.__Load.append(NewParcel)
        self.__TotalWeight += NewParcel.Weight

    def DeliverParcel(self):
        if len(self.__Load) == 0:
            return None
        Delivered = self.__Load.pop()
        self.__TotalWeight -= Delivered.Weight
        self.__Delivered += 1
        return Delivered

    def IsEmpty(self):
        return len(self.__Load) == 0

    def GetDelivered(self):
        return self.__Delivered

    def Report(self):
        print(self.__VanName, "carrying", len(self.__Load), "parcel(s),", self.__TotalWeight, "kg")


class Depot:
    def __init__(self, Seed):
        random.seed(Seed)
        self.__Queue = ParcelQueue(QUEUE_CAPACITY)
        self.__Vans = []
        for Count in range(1, NUMBER_OF_VANS + 1):
            self.__Vans.append(Van("Van" + str(Count), VAN_CAPACITY))
        self.__Rejected = 0
        self.__Time = 0

    def __ParcelsArrive(self):
        Arrivals = random.randint(0, 3)
        for Count in range(Arrivals):
            NewParcel = Parcel(random.randint(1, 20), random.randint(1, 10) == 1)
            if not self.__Queue.Enqueue(NewParcel):
                self.__Rejected += 1
                print("Queue full:", NewParcel.GetDescription(), "turned away")

    def __LoadVans(self):
        for CurrentVan in self.__Vans:
            Loading = True
            while Loading and not self.__Queue.IsEmpty():
                NextParcel = self.__Queue.Dequeue()
                if CurrentVan.CanLoad(NextParcel):
                    CurrentVan.LoadParcel(NextParcel)
                else:
                    self.__Queue.Enqueue(NextParcel)
                    Loading = False

    def __Deliver(self):
        for CurrentVan in self.__Vans:
            if self.__Time % 3 == 0 and not CurrentVan.IsEmpty():
                Delivered = CurrentVan.DeliverParcel()
                print(CurrentVan.GetName(), "delivered", Delivered.GetDescription())

    def RunStep(self):
        self.__Time += 1
        print("--- Time", self.__Time, "---")
        self.__ParcelsArrive()
        self.__LoadVans()
        self.__Deliver()
        print("Waiting in queue:", self.__Queue.GetSize())

    def Summary(self):
        Total = 0
        for CurrentVan in self.__Vans:
            CurrentVan.Report()
            Total += CurrentVan.GetDelivered()
        print("Delivered:", Total, " Turned away:", self.__Rejected)


def GetNumberOfSteps():
    Steps = 0
    while Steps < 1 or Steps > 50:
        Answer = input("How many time steps (1-50)? ")
        if Answer.isdigit():
            Steps = int(Answer)
    return Steps


def Main():
    Seed = input("Enter a seed (or press Enter): ")
    if Seed == "":
        Seed = None
    MyDepot = Depot(Seed)
    for Step in range(GetNumberOfSteps()):
        MyDepot.RunStep()
    MyDepot.Summary()


if __name__ == "__main__":
    Main()

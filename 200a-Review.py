#!python3


def getIntegers(myList):
    integers = []
    myList.append(integers)  
    for i in myList:
        if isinstance(i, int):
            integers.append(i)
    return integers

def getFactor(myList,number):
    factors = []
    for i in myList:
     if number % (i+1) == 0:
        factors.append(i+1)
    return factors

def getNegatives(myList):
    negatives = [] 
    for i in myList:
        if i<0:
            negatives.append(i)        
    return negatives

def getIntersection(list1,list2):
    common=[x for x in list1 if x in list2]
    return common


def getUnion(list1,list2):
    
    union = (list1+list2)
    union.sort()
    union =list(dict.fromkeys(union))

    return union   

def getMerge(list1,list2):
    for i in range(len(list2)):
     if i in list1 and i in list2:
         test=list1.index(i)
         list1.insert(test,i)
         list2.remove(i)
    list1 = list1+list2
    return list1



def main():
    easy1 = [5,10,15,2,4,6,8]
    easy2 = [-2,-4,-6,2,4,6,0.1]
    numbers1 = [3,5,8,12,11,19,10,7,2,15,25,34,16,32,50,60,100,-3,0.25]
    numbers2 = [3,7,11,15,19,23,27,31,35,39,44,50]
    try:
        assert getIntegers([3,4,1.2,1.3,5]) == [3,4,5]
        assert getFactor(range(10),12) == [1,2,3,4,6]
        assert getNegatives([-3,-1,0,1,4]) == [-3,-1]
        assert getUnion(easy1,easy2) == [-6, -4, -2, 0.1, 2, 4, 5, 6, 8, 10, 15]
        assert getIntersection(easy1,easy2) == [2,4,6]
        assert getMerge(easy1,easy2) == [5,10,15,2,2,4,4,6,6,8,-2,-4,-6,0.1]
        print("All assertions passed")
    except:
        print("At least 1 assertion failed")

if __name__ == "__main__":
    main()

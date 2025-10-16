import argparse

class PointerCheck:
    def __init__(self,offset,res=''):
        self.offset = offset 
        self.index = 0  # we store each index after increment by offset, for use in iterative loop
        self.res = ''


def IncrementCycle(maxLength,maxCycle):
    curList =  [ i for i in range(1,maxLength + 1) ] 

    # We examine the + 1 to + n - 1 range
    # When it is n , it is equivalent to staying at the same spot 

    # Note that we don't care about +0 or +n because they are the same,
    # we are only concerned about the + 1 to + n - 1 range
    allPointer = [PointerCheck(i) for i in range(1,maxLength) ]


    #1 Cycle is equivalent to n times, so if we wanted to see 2 cycles, n * 2 times
    iterateTimes = maxLength * maxCycle

    for i in range(iterateTimes):

        #Formatting 
        checkStr = ',' if ((i + 1) % maxLength ) != 0 else '|'
        for j in range(len(allPointer)):
            allPointer[j].res += str(curList[allPointer[j].index]) + checkStr
            allPointer[j].index = (allPointer[j].index +allPointer[j].offset) % len(curList)

    print('Initial List: \n',curList)
    for i in allPointer:
        print('+', i.offset ,'( n - ', maxLength - i.offset,')' , ' : |'+ i.res)


if __name__ =='__main__':

    parser = argparse.ArgumentParser(
                    prog='Fast and slow pointer',
                    description='For problems involving cycles, this is a quick script to verify the patterns for increments of 1 to n - 1',
                    epilog='')

    parser.add_argument('-l', '--length',required=True)      
    parser.add_argument('-c', '--cycle',required=True)      

    args = parser.parse_args()
    IncrementCycle(int(args.length),int(args.cycle))

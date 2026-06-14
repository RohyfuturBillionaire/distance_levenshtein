def fnDecompo(n):
    decompo = []
    if n ==1:
        return [[1]]
    else :
     decompo.append([n])
    #  if n % 2 == 0:
    #     stint=[]
    #     # print(n/2)
    #     decompo.append([int(n/2),int(n/2)])
    #     # decompo.append([2,)
    #     for x in range(0,int(n/2)):
    #        stint.append(2)
    #     # stint = stint[:-1]
    #     decompo.append(stint)

    #  elif n % 2 == 1:
    #     if n -3 !=0:
    #         decompo.append([3,(n-3)])
    #     elif n % 3 == 0 :
    #         stint=[]
    #     #     decompo.append([3])
    #         for x in range(0,int(n/3)):
    #             stint.append(3)
    #     # stint = stint[:-1]
    #         decompo.append(stint)
     for i in fnDecompo(n-1):
            # print(i)
            if len(i) == 1 and i[0] != 1:
                print(n, i[0])
                # print(n%i[0])
                if n % i[0] == 0:
                    # print(i[0])
                    for x in range(0,int(n/i[0])):
                        decompo.append([i[0]])
                # return decompo
            decompo.append(i + [1])
    return decompo

if __name__ == "__main__":
    print(fnDecompo(4))



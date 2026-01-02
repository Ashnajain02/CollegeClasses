

def streaks(lst):  
        """Get the lengths of all the streaks of the same element in a sequence."""
        rets = []  # list of (element, length) tuples
        prev = lst[0]
        curr_len = 1

        #[1, 1, 0, 0, 1, 0, -1]
        #[(1, 2) (0, 2) (1, 1) (0, 1) (-1, 1)]
        #rets: [(1, 2) (1, 4) (0, 2) (1, 3) (1, 1) (1, 2) (0, 0), (-1, 1)]
        for curr in lst[1:]:
            #iterating through streak
            if curr == prev:
                curr_len += 1
            elif curr == 0 and prev != 0:
                print("append1")
                rets.append((prev, curr_len))
                zero_len = curr_len
                localPrev = curr
                localCurr = curr
                print("localPrev: ", localPrev)
                print("curr: ", curr)
                while(localCurr == localPrev):
                    zero_len += 1
                if(zero_len > curr_len):
                    print("append2")
                    rets.append((prev, curr_len))
                    prev = curr
                    curr_len = 1

            elif prev == 0 and curr != 0:
                print("append3")
                rets.append((prev, curr_len))
                localPrev = curr
                for localCurr in lst[curr:]:
                    if localCurr == localPrev:
                        curr_len += 1
                    else:
                        print("append4")
                        rets.append((prev, curr_len))
                        prev = curr
                        curr_len = 1
            else:
                #end of curr streak
                print("append5")
                rets.append((prev, curr_len))
                prev = curr
                curr_len = 1
        #rets.append((prev, curr_len))
        return rets

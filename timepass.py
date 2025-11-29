def solve(str):
    left = 0
    right = len(str) - 1
    cnt = 0
    while left<=right:
        if cnt==2:
            return False
        if str[left]==str[right]:
            left+=1
            right-=1

        else:
            if str[left+1]==str[right]:
                left+=1
                cnt+=1
                continue
            elif str[left]==str[right-1]:
                right-=1
                continue
            else:
                return False
        

    return True


print(solve("ababb"))
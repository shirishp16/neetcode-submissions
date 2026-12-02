class Solution:
    def simplifyPath(self, path: str) -> str:
    
        stack = []
        dirs = path.split('/')

        for word in dirs:
            if word == '' or word == '.':
                continue
            elif word == '..':
                if stack:
                    stack.pop()
            else:
                stack.append(word)
        
        new = '/'
        new += '/'.join(stack)

        return new
    

    

                    

                
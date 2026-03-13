class Pawn():
    def __init__(self):
        self.hasBeenMoved = False
        self.en_passant_possible = True
    def possibleMoves(self,curPos,color,obj):  #obj is instance of Board class from board.py
        possible_moves=[]
        if color=='white':
            if self.hasBeenMoved==False:
                if obj.isTherePiece(curPos+20)==False and obj.isTherePiece(curPos+10)==False:
                    possible_moves.append(curPos+20)

            if obj.isTherePiece(curPos+10)==False:
                    possible_moves.append(curPos+10)

            temp = obj.isTherePiece(curPos+9)
            if temp and isinstance(temp, list):
                if temp[1]=='black':
                    possible_moves.append(curPos+9)

            temp = obj.isTherePiece(curPos+11)
            if temp and isinstance(temp, list):
                if temp[1]=='black':
                    possible_moves.append(curPos+11)
       
        if color=='black':
            if self.hasBeenMoved==False:
                if obj.isTherePiece(curPos-20)==False and obj.isTherePiece(curPos-10)==False:
                    possible_moves.append(curPos-20)

            if obj.isTherePiece(curPos-10)==False:
                    possible_moves.append(curPos-10)

            temp = obj.isTherePiece(curPos-9)
            if temp and isinstance(temp, list):
                if temp[1]=='white':
                    possible_moves.append(curPos-9)

            temp = obj.isTherePiece(curPos-11)
            if temp and isinstance(temp, list):
                if temp[1]=='white':
                    possible_moves.append(curPos-11)

        return possible_moves

class Rook:
    def __init__(self):
        self.hasBeenMoved = False
    def possibleMoves(self,curPos,color,obj):
        possible_moves=[]
        temp=curPos
        while temp<90:  #towards top
            temp+=10
            haiKya = obj.isTherePiece(temp)
            if haiKya==False:
                possible_moves.append(temp)
            elif isinstance(haiKya, list):
                if haiKya[1]!=color:
                    possible_moves.append(temp)
                break
        temp=curPos
        while temp>10: #towards bottom
            temp-=10
            haiKya = obj.isTherePiece(temp)
            if haiKya==False:
                possible_moves.append(temp)
            elif isinstance(haiKya, list):
                if haiKya[1]!=color:
                    possible_moves.append(temp)
                break
        temp=curPos
        while temp%10<9: #towards right
            temp+=1
            haiKya = obj.isTherePiece(temp)
            if haiKya==False:
                possible_moves.append(temp)
            elif isinstance(haiKya, list):
                if haiKya[1]!=color:
                    possible_moves.append(temp)
                break
        temp=curPos
        while temp%10>0: #towards left
            temp-=1
            haiKya = obj.isTherePiece(temp)
            if haiKya==False:
                possible_moves.append(temp)
            elif isinstance(haiKya, list):
                if haiKya[1]!=color:
                    possible_moves.append(temp)
                break

        return possible_moves
    
class Knight:
    def possibleMoves(self,curPos,color,obj):
        possible_moves=[]
        temp = obj.isTherePiece(curPos+21)
        if temp==False or (isinstance(temp, list) and temp[1]!=color):
            possible_moves.append(curPos+21)
        
        temp = obj.isTherePiece(curPos+19)
        if temp==False or (isinstance(temp, list) and temp[1]!=color):
            possible_moves.append(curPos+19)
        
        temp = obj.isTherePiece(curPos-21)
        if temp==False or (isinstance(temp, list) and temp[1]!=color):
            possible_moves.append(curPos-21)

        temp = obj.isTherePiece(curPos-19)
        if temp==False or (isinstance(temp, list) and temp[1]!=color):
            possible_moves.append(curPos-19)
        
        temp = obj.isTherePiece(curPos+12)
        if temp==False or (isinstance(temp, list) and temp[1]!=color):
            possible_moves.append(curPos+12)
        
        temp = obj.isTherePiece(curPos+8)
        if temp==False or (isinstance(temp, list) and temp[1]!=color):
            possible_moves.append(curPos+8)

        temp = obj.isTherePiece(curPos-8)
        if temp==False or (isinstance(temp, list) and temp[1]!=color):
            possible_moves.append(curPos-8)
        
        temp = obj.isTherePiece(curPos-12)
        if temp==False or (isinstance(temp, list) and temp[1]!=color):
            possible_moves.append(curPos-12)

        return possible_moves
    
class Bishop:
    def possibleMoves(self,curPos,color,obj):
        possible_moves=[]
        noise=1
        tempPos=curPos
        while tempPos<89 :     #idk why i did it so complex just do tempPos+11
            temp = obj.isTherePiece(tempPos+10+noise)
            if temp==False or (isinstance(temp, list) and temp[1]!=color):
                possible_moves.append(tempPos+10+noise)
                if isinstance(temp, list) and temp[1]!=color:
                    break
            if isinstance(temp, list) and temp[1]==color:
                break
            if isinstance(temp, str):
                break
            noise+=1
            tempPos+=10

        noise=1
        tempPos=curPos
        while tempPos>10:
            temp = obj.isTherePiece(tempPos-10-noise)
            if temp==False or (isinstance(temp, list) and temp[1]!=color):
                possible_moves.append(tempPos-10-noise)
                if isinstance(temp, list) and temp[1]!=color:
                    break
            if isinstance(temp, list) and temp[1]==color:
                break
            if isinstance(temp, str):
                break
            noise+=1
            tempPos-=10   
        
        tempPos=curPos
        while tempPos<89:     
            temp = obj.isTherePiece(tempPos+9)
            if temp==False or (isinstance(temp, list) and temp[1]!=color):
                possible_moves.append(tempPos+9)
                if isinstance(temp, list) and temp[1]!=color:
                    break
            if isinstance(temp, list) and temp[1]==color:
                break
            if isinstance(temp, str):
                break
            tempPos+=9

        tempPos=curPos
        while tempPos>10:     
            temp = obj.isTherePiece(tempPos-9)
            if temp==False or (isinstance(temp, list) and temp[1]!=color):
                possible_moves.append(tempPos-9)
                if isinstance(temp, list) and temp[1]!=color:
                    break
            if isinstance(temp, list) and temp[1]==color:
                break
            if isinstance(temp, str):
                break
            tempPos-=9
        return possible_moves

class Queen:
    def possibleMoves(self,curPos,color,obj):
        arr1 = Rook().possibleMoves(curPos, color, obj)
        arr2 = Bishop().possibleMoves(curPos, color, obj)
        return list(set(arr1) | set(arr2))

class King:
    def __init__(self):
        self.hasBeenMoved = False
    def possibleMoves(self,curPos,color,obj):
        possible_moves=[]

        temp = obj.isTherePiece(curPos+1)
        if temp==False or (isinstance(temp, list) and temp[1]!=color):  #need to add check logic
                possible_moves.append(curPos+1)
        temp = obj.isTherePiece(curPos-1)
        if temp==False or (isinstance(temp, list) and temp[1]!=color):  #need to add check logic
                possible_moves.append(curPos-1)
        temp = obj.isTherePiece(curPos+10)
        if temp==False or (isinstance(temp, list) and temp[1]!=color):  #need to add check logic
                possible_moves.append(curPos+10)
        temp = obj.isTherePiece(curPos-10)
        if temp==False or (isinstance(temp, list) and temp[1]!=color):  #need to add check logic
                possible_moves.append(curPos-10)
        temp = obj.isTherePiece(curPos+11)
        if temp==False or (isinstance(temp, list) and temp[1]!=color):  #need to add check logic
                possible_moves.append(curPos+11)
        temp = obj.isTherePiece(curPos+9)
        if temp==False or (isinstance(temp, list) and temp[1]!=color):  #need to add check logic
                possible_moves.append(curPos+9)
        temp = obj.isTherePiece(curPos-9)
        if temp==False or (isinstance(temp, list) and temp[1]!=color):  #need to add check logic
                possible_moves.append(curPos-9)
        temp = obj.isTherePiece(curPos-11)
        if temp==False or (isinstance(temp, list) and temp[1]!=color):  #need to add check logic
                possible_moves.append(curPos-11)
        return possible_moves

class Board:
    def __init__(self): #Initialize the board with pieces
        self.pieces={}
        for i in range(21,29,1):
            self.pieces[i] = ['pawn','white']
        for i in range(71,79,1):
            self.pieces[i] = ['pawn','black']

        ww=['rook','knight','bishop','queen','king','bishop','knight','rook']
        for i in range(11,19,1):
            temp = ww.pop(0)
            self.pieces[i] = [temp,'white']
            self.pieces[i+70] = [temp,'black']
            
    def movePiece(self,oldPos,newPos):  #updates the board when a piece is moved
        if oldPos in self.pieces:
            self.pieces[newPos]=self.pieces.pop(oldPos)
        else:
            raise Exception("Invalid! No piece on the oldPos")

    def isTherePiece(self,pos):  #check is a position is empty or ocupied, if occupied it returns the piece
        if pos in self.pieces:
            return self.pieces[pos]
        row = pos // 10
        col = pos % 10
        if 1 <= row <= 8 and 1 <= col <= 8:
            return False
        return "outOfBound"


        
a = Board()
# print(a.pieces)
print(a.isTherePiece(75))
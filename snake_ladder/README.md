

# Requirements
1. There will be n players who start from position 1
2. Game will be played on a numbered board, typically with 100 cells
3. There will be snakes and ladders connecting certain cells
4. If a player lands on a cell with the head of a snake, they should slide down to the cell with the tail of the snake.
5. If a player lands on a cell with the base of a ladder, they should climb up to the cell at the top of the ladder.
6. The game should continue until one of the players reaches the final cell on the board.


Entities:
1. player
2. board
3. dice
4. piece

player starts from 1-> takes as many steps as shown on dice -> if they land on base of ladder then move up, if land on head of snake then move down
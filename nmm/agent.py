import random
from typing import Tuple
from nmm.players import Player
from nmm.boards import Board
from nmm.players import PlayerState


class AIAgent(Player):
    def __init__(self, name: str):
        super().__init__(name)

    def __call__(self, board: Board, state: PlayerState) -> Tuple[int, int, int]:
        """This method is called when the AI agent needs to make a move.

        Args:
            board: The current state of the board.
            state: The current state of the player (either PLACING or KILLING).

        Returns:
            A tuple containing the index of the cell to place the piece, 
            or the index of the cell to remove the piece.
        """

        if state == PlayerState.PLACING:
            # Get the best cell to place the piece
            empty_cells = board.get_empty_cells()
            if len(empty_cells) > 0:
                # Placeholder for choosing a good position
                return random.choice(empty_cells).index

        elif state == PlayerState.KILLING:
            # Kill an opponent's piece strategically
            opponent_cells = board.get_other_player_cells(self.name)
            if len(opponent_cells) > 0:
                # Target pieces not in mills first
                for cell in opponent_cells:
                    board.check_mills()  # Ensure mill data is updated
                    if not any(cell in mill.cells for mill in board.mills if mill.owner != self.name):
                        return cell.index
                # If all pieces are in mills, target any piece
                return random.choice(opponent_cells).index

        # Fallback
        return None

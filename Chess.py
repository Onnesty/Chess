# Personal Project by Onnesty "Delulu Final Boss"

# Learn minimax
 

import random
import customtkinter as ctk
from PIL import Image

class Images():
    def __init__ (self):

        StdPieceSize = (main.App_Width)*0.075
        # White Pieces
        self.w_pawn = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/w_pawn.png"), size = (StdPieceSize - 10,StdPieceSize))

        self.w_rook = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/w_rook.png"), size = (StdPieceSize - 10,StdPieceSize))

        self.w_knight = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/w_knight.png"), size = (StdPieceSize, StdPieceSize))

        self.w_bishop = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/w_bishop.png"), size = (StdPieceSize, StdPieceSize))

        self.w_queen = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/w_queen.png"), size = (StdPieceSize, StdPieceSize))

        self.w_king = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/w_king.png"), size = (StdPieceSize, StdPieceSize))

        # Mini Versions
        self.w_rookm = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/w_rook.png"), size = (StdPieceSize - 20, StdPieceSize - 20))

        self.w_knightm = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/w_knight.png"), size = (StdPieceSize - 20, StdPieceSize - 20))

        self.w_bishopm = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/w_bishop.png"), size = (StdPieceSize - 20, StdPieceSize - 20))

        self.w_queenm = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/w_queen.png"), size = (StdPieceSize - 20, StdPieceSize - 20))


        # Black Pieces
        self.b_pawn = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/b_pawn.png"), size = (StdPieceSize - 10, StdPieceSize))

        self.b_rook = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/b_rook.png"), size = (StdPieceSize - 10, StdPieceSize))

        self.b_knight = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/b_knight.png"), size = (StdPieceSize, StdPieceSize))

        self.b_bishop = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/b_bishop.png"), size = (StdPieceSize, StdPieceSize))

        self.b_queen = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/b_queen.png"), size = (StdPieceSize, StdPieceSize))

        self.b_king = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/b_king.png"), size = (StdPieceSize, StdPieceSize))

        # Mini Versions
        self.b_rookm = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/b_rook.png"), size = (StdPieceSize - 20, StdPieceSize - 20))

        self.b_knightm = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/b_knight.png"), size = (StdPieceSize - 20, StdPieceSize - 20))

        self.b_bishopm = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/b_bishop.png"), size = (StdPieceSize - 20, StdPieceSize - 20))

        self.b_queenm = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/b_queen.png"), size = (StdPieceSize - 20, StdPieceSize - 20))

        # Images in Menu Buttons
        self.classic_image = ctk.CTkImage (dark_image = Image.open("Chess_Pics/chess_classic.png"), size = (main.App_Height/3, main.App_Width/3))

        self.random_img = ctk.CTkImage (dark_image = Image.open("Chess_Pics/chess_rnd.png"), size = (main.App_Height/3,main.App_Width/3))

        self.wplayer_image = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/w_pawn.png"), size = (main.App_Height/15, main.App_Height/15 + 10))

        self.bplayer_image = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/b_pawn.png"), size = (main.App_Height/15, main.App_Height/15 + 10))

        # Pointer IMG
        self.pointer_img = ctk.CTkImage (dark_image = Image.open ("Chess_Pics/move_marker.png"), size = (main.App_Width*0.025,main.App_Width*0.025))
        
        
# Handles Menu Generation and Logic, Board Generation, Generation of other stuff
class Main():

    def __init__ (self):
        self.App = ctk.CTk()

        Device_Screen_Width = self.App.winfo_screenwidth()
        Device_Screen_Height = self.App.winfo_screenheight()
        
        self.App_Width = int (Device_Screen_Width * 0.416667)
        self.App_Height = int (Device_Screen_Height * 0.833334)
        
        AppGeometry = f"{self.App_Width}x{self.App_Height}"
        
        self.App.title ("Chess Game")
        self.App.geometry (AppGeometry)
        self.App.resizable (False, False)
        self.App.bind ("<Button-3>", logic.clear_move_rclick) # Right Click to cancel move
        ctk.set_appearance_mode ("dark")

        # VARIABLES

        self.Rows = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
        self.CurrentTileClr = None
        self.LightTileClr = "#ecd3b9" # Light Tiles
        self.DarkTileClr = '#986855' # Dark Tiles
        self.Current_Player = "White"
        self.Columns = range(1,9) 
        self.DefaultPosition = [ 
            ('A1','w_rook'),('A2', "w_pawn"), ('B1','w_knight'),('B2', 'w_pawn'),('C1', 'w_bishop'),('C2', 'w_pawn'),('D1', 'w_queen'),('D2', 'w_pawn'),('E1', 'w_king'),('E2', 'w_pawn'),('F1', 'w_bishop'),('F2', 'w_pawn'),('G1','w_knight'),('G2', 'w_pawn'),('H1', 'w_rook'),('H2', 'w_pawn'), # White
            ('A8','b_rook'),('A7', "b_pawn"), ('B8','b_knight'),('B7', 'b_pawn'),('C8', 'b_bishop'),('C7', 'b_pawn'),('D8', 'b_queen'),('D7', 'b_pawn'),('E8', 'b_king'),('E7', 'b_pawn'),('F8', 'b_bishop'),('F7', 'b_pawn'),('G8','b_knight'),('G7', 'b_pawn'),('H8', 'b_rook'),('H7', 'b_pawn') # Black
        ]
        self.WhiteOfficialTiles = [('A1','w_rook'),('B1','w_knight'),('C1', 'w_bishop'),('D1', 'w_queen'),('E1', 'w_king'),('F1', 'w_bishop'),('G1','w_knight'),('H1', 'w_rook')]
        self.BlackOfficialTiles = [('A8','b_rook'),('B8','b_knight'),('C8', 'b_bishop'),('D8', 'b_queen'),('E8', 'b_king'),('F8', 'b_bishop'),('G8','b_knight'),('H8', 'b_rook')]


        
    def start_menu (self):
        self.menu_frame = ctk.CTkFrame(master = self.App, fg_color = '#242424')
        self.menu_frame.place (relx = 0.5, rely = 0.5, anchor = 'center', relwidth = 1, relheight = 1)
        

        #Labels of the Modes
        self.clsc_label = ctk.CTkLabel(master = self.menu_frame, text = "Classic",  font = ("Century Schoolbook", self.App_Width*0.05, "bold"), fg_color = "transparent", text_color = "lightgray", corner_radius = 10)
        self.clsc_label.place (relx = 0.5, rely = 0.035, anchor = "n")
        self.rnd_label = ctk.CTkLabel(master = self.menu_frame, text = "Fischer Random",  font = ("Century Schoolbook", self.App_Width*0.05, "bold"), fg_color = "transparent", text_color = "lightgray", corner_radius = 10)
        self.rnd_label.place (relx = 0.5, rely = 0.54, anchor = "n")
        
        # Mode Buttons
        self.clsc_button = ctk.CTkButton (master = self.menu_frame, text = "", image = img.classic_image, fg_color = "white", hover_color = "white", corner_radius = 0, command = lambda: (main.clear(), self.generate_board(self.Current_Player), self.generate_piece('Classic')) )
        self.clsc_button.place (relx = 0.5, rely = 0.1, anchor = "n")
        self.rnd_button = ctk.CTkButton (master = self.menu_frame, text = "", image = img.random_img, fg_color = "white", hover_color = "white", corner_radius = 0, command = lambda: (main.clear(), self.generate_board(self.Current_Player), self.generate_piece('Randomize')) )
        self.rnd_button.place (relx = 0.5, rely = 0.6, anchor = "n")

        # Player Picker
        self.picker_frame = ctk.CTkFrame (master = self.menu_frame, fg_color = "#242424", bg_color = "transparent")
        self.picker_frame.place (relx = 0.9, rely = 0.1, anchor = "center", relwidth = 0.1875, relheight = 0.16667)

        self.picker_button = ctk.CTkButton (master = self.picker_frame, text = "", image = img.wplayer_image, fg_color = "transparent", hover_color = "#242424", corner_radius = 50, command = lambda: self.switch_player())
        self.picker_button.place (relx = 0.5, rely = 0.7, anchor = "center")

        self.picker_label = ctk.CTkLabel (master = self.picker_frame, text = f" Play as \n {self.Current_Player}",  font = ("Century Schoolbook", self.App_Width*0.03, "bold"), fg_color = "transparent", text_color ="lightgray", corner_radius = 10)
        self.picker_label.place (relx = 0.5, rely = 0.2, anchor = "center")

        # Settings Button Entry
        self.settings_button = ctk.CTkButton(master = self.menu_frame, text = 'SETTINGS', font = ("Century Schoolbook", self.App_Width*0.02, "bold"), fg_color = 'gray', text_color = 'lightgray',
                                             command = settings_class.settings_tab)
        self.settings_button.place (relx = 0.01, rely = 0.01, anchor = "nw", relwidth = 0.14)


        self.App.mainloop() 
        

    def switch_player(self):
        if self.Current_Player == "White":
            self.Current_Player = "Black"
            self.picker_button.configure (image = img.bplayer_image)
            self.picker_label.configure (text = f" Play as \n {self.Current_Player}")
        else:
            self.Current_Player = "White"
            self.picker_button.configure (image = img.wplayer_image)
            self.picker_label.configure (text = f" Play as \n {self.Current_Player}")


    def clear(self): # Clears the main root to generate the board
        self.menu_frame.place_forget()
    

    def generate_board(self, Player):
        self.BoardFrame = ctk.CTkFrame(master = self.App, fg_color = "white", bg_color = "transparent")
        self.BoardFrame.place (relx = 0.5, rely = 0.47, anchor = "center", relwidth = 0.9, relheight = 0.8)
        
        self.ResignButton = ctk.CTkButton(master = self.App, text = 'RESIGN / MAIN MENU', font = ("Century Schoolbook", self.App_Width*0.02, "bold"), fg_color = 'gray', text_color = 'lightgray', hover_color = '#840827', command = self.resign)
        self.ResignButton.place (relx = 0, rely = 0, anchor = 'nw', relwidth = 0.25)

        for row in self.Rows:
            for column in self.Columns:
                Slot = row + str(column)

                if self.CurrentTileClr == self.LightTileClr: # Reads the previous color and changes it to the other color
                    self.CurrentTileClr = self.DarkTileClr
                elif self.CurrentTileClr == self.DarkTileClr:
                    self.CurrentTileClr = self.LightTileClr

                if Slot in ['B1','D1','F1','H1']: # States the starting colors of each column (Bottom to Top from white perspective)
                    self.CurrentTileClr = self.LightTileClr
                elif Slot in ['A1','C1','E1','G1']:
                    self.CurrentTileClr = self.DarkTileClr

                # Different Board Generation depending on White or Black since their perspectives are different
                if Player == "White":
                    Button = ctk.CTkButton (master = self.BoardFrame, text = " ", font = ('Arial', 1), compound = 'top', fg_color = self.CurrentTileClr, hover_color = self.CurrentTileClr, corner_radius = 0, command = lambda Key = Slot: logic.main(Key))
                    Button.place (relx = 0 + (0.125 * (self.Rows.index(row))), rely = 1 - (0.125 * (column - 1)), anchor = "sw", relwidth = 0.125, relheight = 0.125) # Start at Bottom Left ( Where A1 is )
                    # Initialize all the attributes, need to give them attributes even though its not used since every slot is going to need it
                    Button.resident = None # indicates the piece within the button
                    Button.ismarker = False # indicates that this has a marker image and shall be removed after every move
                    Button.iscapture = False # indicates that this has a capture marker and shall be reverted back after every move
                    Button.isPinned = False # indicates that this is Pinned ( it has a king directly behind it )
                    Button.PinnedBy = None # indicates that this piece is pinned by this slot 
                    Button.isProtected = False # indicates that this piece is protected so the opposing king cannot take this 
                    Button.isAttacked = False # indicates that this slot is attacked and thus the opposing king cannot go on this
                    Button.CheckedTile = False # indicates that this tile is in the path between the checker and the king
                    Button.CheckingSlot = False # Indicates that this tile is the one checking the king
                    Button.isCastle = False # Indicates that a king moved here to castle

                    
                    Button.color = self.CurrentTileClr
                    logic.Board_Dictionary [Slot] = Button
                elif Player == "Black":
                    Button = ctk.CTkButton (master = self.BoardFrame, text = " ", font = ('Arial', 1), compound = 'top', fg_color = self.CurrentTileClr, hover_color = self.CurrentTileClr, corner_radius = 0, command = lambda Key = Slot: logic.main(Key))
                    Button.place (relx = 1 - (0.125 * (self.Rows.index(row))), rely = 0 + (0.125 * (column - 1)), anchor = "ne", relwidth = 0.125, relheight = 0.125) # Start at Top Right ( Where A1 is )
                    # Initialize all the attributes, need to give them attributes even though its not used since every slot is going to need it
                    Button.resident = None 
                    Button.ismarker = False  
                    Button.iscapture = False
                    Button.isPinned = False
                    Button.PinnedBy = None
                    Button.isProtected = False
                    Button.isAttacked = False
                    Button.CheckedTile = False
                    Button.CheckingSlot = False
                    Button.isCastle = False
                    
                    Button.color = self.CurrentTileClr
                    logic.Board_Dictionary [Slot] = Button
                    self.Current_Player = 'White' # Ensures that White plays first


    def generate_piece(self, Mode):
        if Mode == 'Classic': # Indicates that this is a normal game
            for (position, piece) in self.DefaultPosition: # Piece generation
                Key = logic.Board_Dictionary.get (position)
                Key.resident = piece
                Key.isfresh = True
                piece = getattr(img,piece)
                Key.configure(image = piece, text_color = 'black')

        elif Mode == 'Randomize': # Indicates that this is a randomized game
            # Randomizing the pieces
            random_position = []
            rnd_num = random.sample(range(0,8), 8) # Creates a list of shuffled words from 0-7, no repeating
            for num, w_position, b_position in zip(rnd_num, self.WhiteOfficialTiles, self.BlackOfficialTiles): # Processes all these lists at the same time, the first items of each list gets iterated first, like list[0] for all then it goes list[1] for all
                random_position.append((w_position[0], self.WhiteOfficialTiles[num][1])) # Appends the current position (The w_position is a tuple and the first item is the position itself), then searches a random index in white_official then accesses its piece, and now that is the corresponding piece of the current position in the for loop
                random_position.append((b_position[0], self.BlackOfficialTiles[num][1])) # Same procces, same raandomization since they use the same random numbers which serve as the order or randomization
            
            # Initializing the deafult board
            for (position, piece) in self.DefaultPosition: # Piece generation
                Key = logic.Board_Dictionary.get (position)
                Key.resident = piece
                Key.isfresh = True
                piece = getattr(img,piece)
                Key.configure(image = piece, text_color = 'black')

            # Initializing the random official, overrides the deafult official position
            for (position, piece) in random_position: # Piece generation
                Key = logic.Board_Dictionary.get (position)
                Key.resident = piece
                Key.isfresh = True
                piece = getattr(img,piece)
                Key.configure(image = piece, text_color = 'black')


    def resign(self):
        self.BoardFrame.place_forget()
        self.ResignButton.place_forget()
        if hasattr(self, "promotion_tab"): # Raises an error if promotion tab is not yet initialized since it is in a function
            self.Promotion_Tab.place_forget()
        if hasattr(self, "Announcement"):
            self.Announcement.place_forget()
        self.Current_Player = 'White'
        logic.Board_Dictionary = {}
        logic.Promotion_Dictionary = {}
        logic.Valid_Moves = []
        logic.Current_ButtonPress = None
        logic.Previous_ButtonPress = None
        self.CurrentTileClr = None
        logic.Check = False
        logic.Move_Type = 'Normal'
        logic.Move_Clearance = True
        self.start_menu()


    def generate_promotion_tab (self):
        self.Promotion_Tab = ctk.CTkFrame (master = self.App, fg_color = self.DarkTileClr, bg_color = 'transparent', corner_radius = 30)
        # Generate Buttons
        for button, place, piece in [('rook_button', 0, ['w_rook', 'b_rook']),('knight_button', 1, ['w_knight', 'b_knight']),('bishop_button', 2, ['w_bishop', 'b_bishop']),('queen_button', 3, ['w_queen', 'b_queen'])]:
            info =  ctk.CTkButton (master = self.Promotion_Tab, text = '', fg_color = self.DarkTileClr, bg_color = 'transparent', hover_color = self.LightTileClr, corner_radius = 10, command = lambda pieces = piece, Player = self.Current_Player: self.promote(pieces, Player))
            info.place (relx = 0.2 + ( 0.2 * place), rely = 0.5, anchor = 'center', relwidth = 0.2223)
            logic.Promotion_Dictionary [button] = info
        # Disable Board
        logic.Move_Clearance = False
        
        # Initialize Promotion Tab
        self.Promotion_Tab.place (relx = 0.5, rely = 0.9, anchor = "n", relwidth = 0.45, relheight = 0.06667)

        # Determine which images to put 
        if self.Current_Player == 'White':
            for button, piece in [('rook_button', 'w_rookm'),('knight_button', 'w_knightm'),('bishop_button','w_bishopm'),('queen_button', 'w_queenm')]:
                Key = logic.Promotion_Dictionary.get (button)
                new_image = getattr (img, piece)
                Key.configure (image = new_image, text_color = 'black')

        elif self.Current_Player == 'Black':
            for button, piece in [('rook_button', 'b_rookm'),('knight_button', 'b_knightm'),('bishop_button','b_bishopm'),('queen_button', 'b_queenm')]:
                Key = logic.Promotion_Dictionary.get (button)
                new_image = getattr (img, piece)
                Key.configure (image = new_image, text_color = 'black')

 
    def promote(self, pieces, player): 
        Key = logic.Board_Dictionary.get (logic.Current_ButtonPress) # The button press responsible for putting the pawn in a promotion slot
        white_img = getattr (img, pieces[0]) # Pieces is [white,black]
        black_img = getattr (img, pieces[1])
        if player == 'White':
            Key.configure (image = white_img, text_color = 'black')
            Key.resident = pieces[0]
        elif player == 'Black':
            Key.configure (image = black_img, text_color = 'black')
            Key.resident = pieces[1]

        # After promotion    
        logic.Move_Clearance = True

        self.Promotion_Tab.place_forget() # Remove the promotion tab

        logic.Post_Move()
    
    def Generate_Announcement_Tab (self, ):

        logic.Move_Clearance = False
        player = 'Black' if self.Current_Player == 'White' else "White"
        message = f"Checkmate By {player}!" if logic.Check else f"Stalemate!"
        self.Announcement = ctk.CTkLabel (self.App, bg_color = 'transparent', fg_color = 'gray', text = message, font = ("Century Schoolbook", 26, "bold"), text_color = 'lightgray', corner_radius = 50 )
        self.Announcement.place(relx = 0.5, rely = 0.01, anchor = 'n', relwidth = 0.4, relheight = 0.055)


# Handles the Settings Tab Logic
class Settings():
    def settings_tab(self, ):
        main.menu_frame.place_forget()
        self.settings_frame = ctk.CTkFrame(master = main.App, fg_color = "#242424",)
        self.settings_frame.place(relx = 0.5, rely = 0.5, anchor = "center", relwidth = 1, relheight = 1)

        # Exit Button
        self.exit_settings_button = ctk.CTkButton(master = self.settings_frame, text = 'MAIN MENU', font = ("Century Schoolbook", main.App_Width*0.02, "bold"), fg_color = 'gray', text_color = 'lightgray', command = self.exit_settings_tab)
        self.exit_settings_button.place (relx = 0.01, rely = 0.01, anchor = "nw", relwidth = 0.15)


        # Tile Change Frame 
        Tile_Change_Frame = ctk.CTkFrame(master = self.settings_frame , fg_color = "#242424")
        Tile_Change_Frame.place (relx = 0.5 , rely = 0.2, anchor = "center", relwidth = 0.7, relheight = 0.2223)
        # Name
        Title = ctk.CTkLabel(master = Tile_Change_Frame, font = ("Century Schoolbook", main.App_Width*0.03, "bold"), text = "Change Tile Color")
        Title.place (relx = 0.5, rely = 0.04, anchor = "center")
        # Tile 1 color 
        self.label_change_tileclr1 = ctk.CTkLabel (master = Tile_Change_Frame, fg_color = main.LightTileClr, text = " ", corner_radius = 20)
        self.label_change_tileclr1.place (relx = 0.3, rely = 0.4, anchor = "center", relwidth = 0.1607, relheight = 0.45)
        entry_change_tileclr1 = ctk.CTkEntry(master = Tile_Change_Frame, width = 150, height = 50, placeholder_text = "#ecd3b9", justify = "center")
        entry_change_tileclr1.place (relx = 0.3, rely = 0.8, anchor = "center", relwidth = 0.2678, relheight = 0.25)
        entry_change_tileclr1.bind("<Return>", lambda event: self.Change_Tile_Color(entry_change_tileclr1.get(), "Tile1"))
        # Tile 2 color
        self.label_change_tileclr2 = ctk.CTkLabel (master = Tile_Change_Frame, fg_color = main.DarkTileClr, text = " ", corner_radius = 20)
        self.label_change_tileclr2.place (relx = 0.7, rely = 0.4, anchor = "center", relwidth = 0.1607, relheight = 0.45)
        entry_change_tileclr2 = ctk.CTkEntry(master = Tile_Change_Frame, placeholder_text = "#986855", justify = "center")
        entry_change_tileclr2.place (relx = 0.7, rely = 0.8, anchor = "center", relwidth = 0.2678, relheight = 0.25)
        entry_change_tileclr2.bind("<Return>", lambda event: self.Change_Tile_Color(entry_change_tileclr2.get(), "Tile2"))


        

    # Change Tile Color Function
    def Change_Tile_Color (self, Color, Type):
        try:
            miscellaneous = ctk.CTkLabel (master = main.App, fg_color = Color)
        except:
            return
        
        if (Type == "Tile1"):
            main.LightTileClr = Color
            self.label_change_tileclr1.configure (fg_color = Color)
        else:
            main.DarkTileClr = Color
            self.label_change_tileclr2.configure (fg_color = Color)

    #
        
        

      
    def exit_settings_tab(self, ):
        self.settings_frame.place_forget()
        main.start_menu()


class Logic():       
    def __init__(self):
        self.Debug_Mode = False

        self.Capture_Clr = '#708e6a'
        self.Board_Dictionary = {}

        self.Valid_Moves = []
        self.Current_ButtonPress = None
        self.Previous_ButtonPress = None
        self.WhitePieces = ['w_pawn', 'w_knight', 'w_bishop', 'w_rook', 'w_queen', 'w_king']
        self.BlackPieces = ['b_pawn', 'b_knight', 'b_bishop', 'b_rook', 'b_queen', 'b_king']
        self.Slots = [
            'A1', 'B1', 'C1', 'D1', 'E1', 'F1', 'G1', 'H1',
            'A2', 'B2', 'C2', 'D2', 'E2', 'F2', 'G2', 'H2',
            'A3', 'B3', 'C3', 'D3', 'E3', 'F3', 'G3', 'H3',
            'A4', 'B4', 'C4', 'D4', 'E4', 'F4', 'G4', 'H4',
            'A5', 'B5', 'C5', 'D5', 'E5', 'F5', 'G5', 'H5',
            'A6', 'B6', 'C6', 'D6', 'E6', 'F6', 'G6', 'H6',
            'A7', 'B7', 'C7', 'D7', 'E7', 'F7', 'G7', 'H7',
            'A8', 'B8', 'C8', 'D8', 'E8', 'F8', 'G8', 'H8'
        ]
        self.WhitePromotionTiles = ['A8', 'B8', 'C8', 'D8', 'E8', 'F8', 'G8', 'H8']
        self.BlackPromotionTiles = ['A1', 'B1', 'C1', 'D1', 'E1', 'F1', 'G1', 'H1']
    
        self.Promotion_Dictionary = {}
        self.Check = False
        self.Move_Clearance = True
        self.Move_Type = 'Normal'


    # Reads Button press and chooses the appropriate logic
    def main (self, Slot): 
        if not self.Move_Clearance: # To easily disable the moves
            return
        
        Key = self.Board_Dictionary.get(Slot)
        self.Previous_ButtonPress = self.Current_ButtonPress
        self.Current_ButtonPress = Slot

        if self.Current_ButtonPress in self.Valid_Moves: # Indicates that the button pressed is one of the valid moves after a certain piece is selected
            self.move_piece() # Go here for more reseting functions

        elif self.Current_ButtonPress != self.Previous_ButtonPress: # Indicates that a new button is pressed. Deletes all the move and capture markers, and processes the new button move
            self.clear_move()


        if self.Check: # IF the Check State is True
            self.Move_Type = "King_Check"
        else:
            self.Move_Type = "Normal"


        if (main.Current_Player == 'White' and Key.resident in self.WhitePieces) or (main.Current_Player == 'Black' and Key.resident in self.BlackPieces): # Only allows entry if the player is White and the player chooses white piece
            if Key.resident == 'w_pawn':
                self.pawn_move(Key, Slot, [1,2], self.Move_Type)
            if Key.resident == 'b_pawn':
                self.pawn_move(Key, Slot, [-1,-2], self.Move_Type)
            if Key.resident.startswith ('rook', 2):
                self.rook_move(Key, Slot, self.Move_Type)
            if Key.resident.startswith ('knight', 2):
                self.knight_move (Key, Slot, self.Move_Type)
            if Key.resident.startswith ('bishop', 2):
                self.bishop_move(Key, Slot, self.Move_Type)
            if Key.resident.startswith ('queen', 2):
                self.queen_move(Key, Slot, self.Move_Type)
            if Key.resident.startswith ('king', 2):
                self.king_move(Key, Slot, self.Move_Type)
            

# Move Generators (Generates the valid tiles/slots a piece can move then it is send to the move analysis for confirmation)
    def pawn_move (self, Key, Slot, move, type): # Calculates the Valid Moves a specific pawn can make
        move_operation = lambda Slot, x : chr(ord(Slot[0])) + str(int(Slot[1]) + x)
        capture_operations = [
            lambda Slot, x : chr(ord(Slot[0]) +  1) + str(int(Slot[1]) + x),
            lambda Slot, x : chr(ord(Slot[0]) - 1) + str(int(Slot[1]) + x)
        ]

        if type == "Normal":
            # Capture
            for operation in capture_operations:
                m_slot = operation (Slot, move[0])
                move_slot = self.Board_Dictionary.get(m_slot)
                self.normal_move(Key, m_slot, move_slot, 'w_pawn', 'b_pawn', True, False)
            # Move
            for i in move:
                m_slot = move_operation (Slot, i)
                move_slot = self.Board_Dictionary.get(m_slot)
                if self.normal_move(Key, m_slot, move_slot, 'w_pawn', 'b_pawn', False, True) == 'break':
                    break
                
                if not Key.isfresh:
                    break # Break on the first one since if its not fresh it cant move 2 squares ahead
        

        if type == 'Threat_Check': 
            for operation in capture_operations:
                m_slot = operation (Slot, move[0])
                move_slot = self.Board_Dictionary.get(m_slot)
                self.Check_Threats(Key, Slot, 1, m_slot, move_slot, operation, 'w_pawn', 'b_pawn', False, False)
        
        if type == 'King_Check':
             # Capture
            for operation in capture_operations:
                m_slot = operation (Slot, move[0])
                move_slot = self.Board_Dictionary.get(m_slot)
                self.King_Check_Moves(Key, m_slot, move_slot, 'w_pawn', 'b_pawn', True, False)
            # Move
            for i in move:
                m_slot = move_operation (Slot, i)
                move_slot = self.Board_Dictionary.get(m_slot)
                if self.King_Check_Moves(Key, m_slot, move_slot, 'w_pawn', 'b_pawn', False, True) == 'break':
                    break
                
                if not Key.isfresh:
                    break # Break on the first one since if its not fresh it cant move 2 squares ahead


    def rook_move (self, Key, Slot, type):
        operations = [
                lambda Slot, i : chr(ord(Slot[0]) + i) + Slot[1], # Will serve as the operation to check in +x direction
                lambda Slot, i : chr(ord(Slot[0]) - i) + Slot[1], # Will serve as the operation to check in -x direction
                lambda Slot, i : Slot[0] + str(int(Slot[1]) + i), # Will serve as the operation to check in +y direction
                lambda Slot, i : Slot[0] + str(int(Slot[1]) - i), # Will serve as the operation to check in -y direction 
            ]
        for operation in operations:
            for i in range (1,8):
                m_slot = operation (Slot, i)
                move_slot = self.Board_Dictionary.get(m_slot)

                if type == 'Normal':
                    if self.normal_move(Key, m_slot, move_slot, 'w_rook', 'b_rook') == 'break':
                        break # Break since it encountered an obstacle so it checks the next direction now (No breaks for pawns, knights, and kings)

                elif type == 'Threat_Check':
                    if self.Check_Threats(Key, Slot, i, m_slot, move_slot, operation, 'w_rook', 'b_rook') == 'break':
                        break # Break since it encountered an obstacle so it checks the next direction now (No breaks for pawns, knights, and kings)

                elif type == 'King_Check':
                    if self.King_Check_Moves(Key, m_slot, move_slot, 'w_rook', 'b_rook') == 'break':
                        break 


    def knight_move (self, Key, Slot, type):
            operations = [
                lambda Slot, i : chr(ord(Slot[0]) + 2) + str(int(Slot[1]) + i), # Will serve as the operation to check in +x direction
                lambda Slot, i : chr(ord(Slot[0]) - 2) + str(int(Slot[1]) + i), # Will serve as the operation to check in -x direction
                lambda Slot, i : chr(ord(Slot[0]) + i) + str(int(Slot[1]) + 2), # Will serve as the operation to check in +y direction
                lambda Slot, i : chr(ord(Slot[0]) + i) + str(int(Slot[1]) - 2), # Will serve as the operation to check in -y direction 
            ]
            for operation in operations:
                for i in [1,-1]:
                    m_slot = operation(Slot, i)
                    move_slot = self.Board_Dictionary.get (m_slot)
                    if type == 'Normal':
                        self.normal_move(Key, m_slot, move_slot, 'w_knight', 'b_knight')

                    elif type == 'Threat_Check':
                       self.Check_Threats(Key, Slot, i, m_slot, move_slot, operation, 'w_knight', 'b_knight', False)
                    
                        
                    elif type == 'King_Check':
                        self.King_Check_Moves(Key, m_slot, move_slot, 'w_knight', 'b_knight')
    

    def bishop_move (self, Key, Slot, type):
        operations = [
                lambda  Slot, i : chr(ord(Slot[0]) + i) + str(int(Slot[1]) + i), # Will serve as the operation to check in NE direction
                lambda  Slot, i : chr(ord(Slot[0]) - i) + str(int(Slot[1]) + i), # Will serve as the operation to check in NW direction
                lambda  Slot, i : chr(ord(Slot[0]) + i) + str(int(Slot[1]) - i), # Will serve as the operation to check in SE direction
                lambda  Slot, i : chr(ord(Slot[0]) - i) + str(int(Slot[1]) - i), # Will serve as the operation to check in SW direction 
            ]
        for operation in operations:
                for i in range (1,8):
                    m_slot = operation(Slot, i)
                    move_slot = self.Board_Dictionary.get (m_slot)

                    if type == 'Normal':
                        if self.normal_move(Key, m_slot, move_slot, 'w_bishop', 'b_bishop') == 'break':
                            break

                    elif type == 'Threat_Check':
                       if self.Check_Threats(Key, Slot, i, m_slot, move_slot, operation, 'w_bishop', 'b_bishop') == 'break':
                           break
                    
                    elif type == 'King_Check':
                        if self.King_Check_Moves(Key, m_slot, move_slot, 'w_bishop', 'b_bishop') == 'break':
                            break


    def queen_move(self, Key, Slot, type):
        operations = [
                lambda Slot, i : chr(ord(Slot[0]) + i) + Slot[1], # Will serve as the operation to check in +x direction
                lambda Slot, i : chr(ord(Slot[0]) - i) + Slot[1], # Will serve as the operation to check in -x direction
                lambda Slot, i : Slot[0] + str(int(Slot[1]) + i), # Will serve as the operation to check in +y direction
                lambda Slot, i : Slot[0] + str(int(Slot[1]) - i), # Will serve as the operation to check in -y direction 
                lambda Slot, i : chr(ord(Slot[0]) + i) + str(int(Slot[1]) + i), # Will serve as the operation to check in NE direction
                lambda Slot, i : chr(ord(Slot[0]) - i) + str(int(Slot[1]) + i), # Will serve as the operation to check in NW direction
                lambda Slot, i : chr(ord(Slot[0]) + i) + str(int(Slot[1]) - i), # Will serve as the operation to check in SE direction
                lambda Slot, i : chr(ord(Slot[0]) - i) + str(int(Slot[1]) - i), # Will serve as the operation to check in SW direction 
            ]
        for operation in operations:
            for i in range (1,8):
                m_slot = operation (Slot, i)
                move_slot = self.Board_Dictionary.get(m_slot)

                if type == 'Normal':
                    if self.normal_move(Key, m_slot, move_slot, 'w_queen', 'b_queen') == 'break':
                        break

                elif type == 'Threat_Check':
                    if self.Check_Threats(Key, Slot, i, m_slot, move_slot, operation, 'w_queen', 'b_queen') == 'break':
                        break
                
                elif type == 'King_Check':
                    if self.King_Check_Moves(Key, m_slot, move_slot, 'w_queen', 'b_queen') == 'break':
                        break


    def king_move (self, Key, Slot, type):
        operations = [
                lambda Slot, i : chr(ord(Slot[0]) + i) + Slot[1], # Will serve as the operation to check in +x direction
                lambda Slot, i : chr(ord(Slot[0]) - i) + Slot[1], # Will serve as the operation to check in -x direction
                lambda Slot, i : Slot[0] + str(int(Slot[1]) + i), # Will serve as the operation to check in +y direction
                lambda Slot, i : Slot[0] + str(int(Slot[1]) - i), # Will serve as the operation to check in -y direction 
                lambda Slot, i : chr(ord(Slot[0]) + i) + str(int(Slot[1]) + i), # Will serve as the operation to check in NE direction
                lambda Slot, i : chr(ord(Slot[0]) - i) + str(int(Slot[1]) + i), # Will serve as the operation to check in NW direction
                lambda Slot, i : chr(ord(Slot[0]) + i) + str(int(Slot[1]) - i), # Will serve as the operation to check in SE direction
                lambda Slot, i : chr(ord(Slot[0]) - i) + str(int(Slot[1]) - i), # Will serve as the operation to check in SW direction 
            ]

        for operation in operations:
            m_slot = operation(Slot, 1)
            move_slot = self.Board_Dictionary.get(m_slot)

            if Key.isfresh:
                self.Castling(Slot) # Processes Castling moves

            if type == 'Normal':
                self.normal_move(Key, m_slot, move_slot, 'w_king', 'b_king')

            elif type == 'Threat_Check': # The King can only technically use the protecting and attacking logic
                self.Check_Threats(Key, Slot, 1, m_slot, move_slot, operation, 'w_king', 'b_king', False)
            
            
            elif type == 'King_Check':
                self.King_Check_Moves(Key, m_slot, move_slot, 'w_king', 'b_king')

    def Castling(self, Slot):
        castling = [ 
                lambda Slot, i : chr(ord(Slot[0]) + i) + Slot[1], # Will serve as the operation to check in +x direction
                lambda Slot, i : chr(ord(Slot[0]) - i) + Slot[1], # Will serve as the operation to check in -x direction
            ]
        for operation in castling:
            for i in range (1,8):
                m_slot = operation(Slot, i)
                move_slot = self.Board_Dictionary.get(m_slot)

                if m_slot in self.Slots and move_slot.resident != None and move_slot.resident.startswith ('rook', 2) and move_slot.isfresh:
                    c_slot = operation(Slot, 2)
                    castle_slot = self.Board_Dictionary.get(c_slot)
                    castle_slot.configure (image = img.pointer_img, text_color = 'black')
                    castle_slot.ismarker = True
                    castle_slot.isCastle = True
                    self.Valid_Moves.append (c_slot)

                elif m_slot in self.Slots and (move_slot.isAttacked or move_slot.resident != None):
                    break



# Move Analyzers (Normal Moves , Moves under Check)
    def normal_move(self, Key, m_slot, move_slot, w_piece, b_piece, Capture = True, Move = True): 
        # Marking of chosen piece
        Key.configure(fg_color = self.Capture_Clr, hover_color = self.Capture_Clr) 
        Key.iscapture = True
        # Capture
        inSlots = m_slot in self.Slots
        iswhite_piece = Key.resident == w_piece and w_piece != 'w_king'
        isblack_piece = Key.resident == b_piece and b_piece != 'b_king'
        iswhite_king = Key.resident == w_piece and w_piece == 'w_king'
        isblack_king = Key.resident == b_piece and b_piece == 'b_king'
        if Capture and ( 
            (iswhite_piece and inSlots and move_slot.resident in self.BlackPieces and Key.isPinned == False) # White Capture
            or  
            (isblack_piece and inSlots and move_slot.resident in self.WhitePieces and Key.isPinned == False) # Black Capture
            or
            (Key.isPinned and Key.PinnedBy == m_slot) # Captures its Pinner ( No need for check since the Pinning logic only allows pins in opposite colors and valid everything )
            or
            (iswhite_king and inSlots and move_slot.resident in self.BlackPieces and move_slot.isProtected == False) # White King Capture
            or  
            (isblack_king and inSlots and move_slot.resident in self.WhitePieces and move_slot.isProtected == False) # Black King Capture
        ):
            move_slot.configure (fg_color = self.Capture_Clr, hover_color = self.Capture_Clr)
            move_slot.iscapture = True
            self.Valid_Moves.append (m_slot)

        # Move
        if Move and ( 
            (iswhite_piece and inSlots and move_slot.resident == None and Key.isPinned == False) # White Move ( no Pin )
            or  
            (isblack_piece and inSlots and move_slot.resident == None and Key.isPinned == False) # Black Move ( no Pin )
            or
            (inSlots and Key.isPinned and Key.PinnedBy == move_slot.PinnedBy and move_slot.resident == None) # Piece Move ( Pinned )
            or
            (iswhite_king and inSlots and move_slot.resident == None and move_slot.isAttacked == False) # White King Move
            or  
            (isblack_king and inSlots and move_slot.resident == None and move_slot.isAttacked == False) # Black King Move
        ):   
            move_slot.configure (image = img.pointer_img, text_color = 'black')
            move_slot.ismarker = True
            self.Valid_Moves.append (m_slot)
        else: return 'break'

    def King_Check_Moves (self, Key, m_slot, move_slot, w_piece, b_piece, Capture = True, Move = True): # In the event of a check
        # Marking of chosen piece
        Key.configure(fg_color = self.Capture_Clr, hover_color = self.Capture_Clr) 
        Key.iscapture = True

        inSlots = m_slot in self.Slots
        iswhite_piece = Key.resident == w_piece and w_piece != 'w_king'
        isblack_piece = Key.resident == b_piece and b_piece != 'b_king'
        iswhite_king = Key.resident == w_piece and w_piece == 'w_king'
        isblack_king = Key.resident == b_piece and b_piece == 'b_king' 

        # Capture
        if Capture and ( 
            (iswhite_piece and inSlots and move_slot.CheckingSlot and not Key.isPinned ) # White Capture
            or  
            (isblack_piece and inSlots and move_slot.CheckingSlot and not Key.isPinned) # Black Capture
            or
            (iswhite_king and inSlots and move_slot.CheckingSlot and not move_slot.isProtected) # White King Capture
            or  
            (isblack_king and inSlots and move_slot.CheckingSlot and not move_slot.isProtected) # Black King Capture
        ):
            move_slot.configure (fg_color = self.Capture_Clr, hover_color = self.Capture_Clr)
            move_slot.iscapture = True
            self.Valid_Moves.append (m_slot)

        # Move
        if Move and ( 
            (iswhite_piece and inSlots and move_slot.CheckedTile and not move_slot.resident and Key.isPinned == False) # White Move ( no Pin )
            or  
            (isblack_piece and inSlots and move_slot.CheckedTile and not move_slot.resident and Key.isPinned == False) # Black Move ( no Pin )
            or
            (iswhite_king and inSlots and not move_slot.CheckedTile and not move_slot.resident and not move_slot.isAttacked) # White King Move
            or  
            (isblack_king and inSlots and not move_slot.CheckedTile and not move_slot.resident and not move_slot.isAttacked) # Black King Move
        ):   
            move_slot.configure (image = img.pointer_img, text_color = 'black')
            move_slot.ismarker = True
            self.Valid_Moves.append (m_slot)
        if (not inSlots or move_slot.resident): return 'break' # Only stops (just for one direction) if its out of bounds or has a resident


# Simulates moves depending on the purpose ( If you want to check for threats or if theres any valid moves at all for a certain type of piece/pieces )
    def Move_Maker(self, purpose): 
        if (purpose == 'Threat_Check' and main.Current_Player == 'White') or ((purpose == 'King_Check' or purpose == 'Normal') and main.Current_Player == 'Black'):
            piece_list = [ (Slot, self.Board_Dictionary.get(Slot)) for Slot in self.Board_Dictionary if self.Board_Dictionary.get(Slot).resident in self.BlackPieces]
        elif (purpose == 'Threat_Check' and main.Current_Player == 'Black') or ((purpose == 'King_Check' or purpose == 'Normal')  and main.Current_Player == 'White'):
            piece_list = [ (Slot, self.Board_Dictionary.get(Slot)) for Slot in self.Board_Dictionary if self.Board_Dictionary.get(Slot).resident in self.WhitePieces]
        for (Slot, Key) in piece_list:
            if Key.resident == 'w_pawn':
                self.pawn_move(Key, Slot, [1,2], purpose)
            if Key.resident == 'b_pawn':
                self.pawn_move(Key, Slot, [-1,-2], purpose)
            if Key.resident.startswith ('rook', 2):
                self.rook_move(Key, Slot, purpose)
            if Key.resident.startswith ('knight', 2):
                self.knight_move (Key, Slot, purpose)
            if Key.resident.startswith ('bishop', 2):
                self.bishop_move(Key, Slot, purpose)
            if Key.resident.startswith ('queen', 2):
                self.queen_move(Key, Slot, purpose)
            if Key.resident.startswith ('king', 2):
                self.king_move(Key, Slot, purpose)

    def Check_Threats(self, Key, Slot, i, m_slot, move_slot, operation, w_piece, b_piece, Check_Pin = True, Check_Ahead = True):
         # Pinning (If a piece of the opposite color is found it checks the pieces ahead ), This also means the termination of the operation since a piece is found
        if (Check_Pin and Key.resident == w_piece and m_slot in self.Slots and move_slot.resident in self.BlackPieces)  or  (Check_Pin == True and Key.resident == b_piece and m_slot in self.Slots and move_slot.resident in self.WhitePieces):
            for j in range (1,7): # Checks 6 slots ahead (The minimum)
                c_slot = operation (Slot, i + j) 
                check_slot = self.Board_Dictionary.get (c_slot)
                if ( 
                    Key.resident == w_piece and c_slot in self.Slots and check_slot.resident != 'b_king' and (check_slot.resident in self.BlackPieces or check_slot.resident in self.WhitePieces)
                    or  
                    Key.resident == b_piece and c_slot in self.Slots and check_slot.resident != 'w_king' and (check_slot.resident in self.WhitePieces or check_slot.resident in self.BlackPieces)
                ):
                    break # If its just another piece of opposite or same color then there is no pin 
                    
                elif Key.resident == w_piece and c_slot in self.Slots and check_slot.resident == 'b_king' or  Key.resident == b_piece and c_slot in self.Slots and check_slot.resident == 'w_king':
                    move_slot.isPinned = True
                    move_slot.PinnedBy = Slot
                    if self.Debug_Mode:
                        move_slot.configure (fg_color = 'orange')
                    c_operation = [+1, -1] # Positive and negative directions
                    for c_op in c_operation:
                        for k in range (1, 7): # Searches the direction towards the king and towards the pinning piece relative to the position of the pinned piece, this is for marking the spots that the pinned piece can move freely
                            c_slot = operation (Slot, i + c_op * k) 
                            check_slot = self.Board_Dictionary.get (c_slot)
                            if c_slot in self.Slots and check_slot.resident == None:
                                check_slot.PinnedBy = Slot
                                if self.Debug_Mode:
                                    check_slot.configure (fg_color = 'orange')
                            else: break # Next operation
                    break

        # Direct Check
        if Key.resident == w_piece and m_slot in self.Slots and move_slot.resident == 'b_king' or  Key.resident == b_piece and m_slot in self.Slots and move_slot.resident == 'w_king':
            self.Check = True
            Key.CheckingSlot = True # The slot of the one checking the king
            if self.Debug_Mode:
                move_slot.configure (fg_color = 'red')
            if Check_Ahead: # This is False for the pawn
                for j in range (1,7):  
                    c_slot = operation (Slot, j) 
                    check_slot = self.Board_Dictionary.get (c_slot)
                    if c_slot in self.Slots and check_slot.resident == None:
                        check_slot.CheckedTile = True  # The slot of the one checking the king
                        if self.Debug_Mode:
                            check_slot.configure (fg_color = 'yellow')
                    elif c_slot in self.Slots and check_slot.resident.startswith('king', 2):
                        c_slot = operation (Slot, j + 1) # Proceeds 1 more tile after the king to say that the king cannot move here
                        check_slot = self.Board_Dictionary.get (c_slot)
                        if c_slot in self.Slots and not check_slot.resident:
                            check_slot.isAttacked = True # Using is Attacked since if its Checked by, the same pieces can move there to block the check which is invalid
                            if self.Debug_Mode:
                                check_slot.configure (fg_color = 'yellow')
                        break
                    else: break
                
        # Protecting (Indicates that a piece is protected, thus the king cannot take it)
        if Key.resident == w_piece and m_slot in self.Slots and move_slot.resident in self.WhitePieces  or  Key.resident == b_piece and m_slot in self.Slots and move_slot.resident in self.BlackPieces:
            move_slot.isProtected = True
            if self.Debug_Mode:
                move_slot.configure (fg_color = 'lightblue')

        # Attack Path (Indicates that this tile is controlled by the piece so the king is not allowed to be here)
        if m_slot in self.Slots and move_slot.resident == None:     
            move_slot.isAttacked = True

        else: # If theres an obstacle piece or the board ends
            return 'break'

        


# Post-Move Clean-up
    def clear_move(self):
        for Slot in self.Slots: # Iterates over all the slots
            Key = self.Board_Dictionary.get(Slot)
            if Key.ismarker:
                Key.configure (image = None, text_color = 'black')
                Key.ismarker = False
            if Key.iscapture:
                Key.configure (fg_color = Key.color, hover_color = Key.color) # Reverts back to color when it was originally made
                Key.iscapture = False           
        self.Valid_Moves = [] # Clears valid move list for the next analysis since clear move indicates that the move is cancelled or done       
    def clear_move_rclick(self, event): # Solely for tkinter bind
        self.clear_move()

    def clear_logic_states(self):
        for Slot in self.Slots: # Iterates over all the slots
            Key = self.Board_Dictionary.get(Slot)

            if Key.resident != None: # Re Generation of Images
                newImage = getattr(img,Key.resident)
                Key.configure (image = newImage, text_color = 'black')
            else:
                Key.configure (image = None, text_color = 'black')


            # The states are cleared after every move to allow for new analysis of states
            if self.Check != False:
                self.Check = False
            if Key.CheckedTile != False:
                Key.CheckedTile = False
                Key.configure (fg_color = Key.color)

            if Key.isProtected:
                Key.isProtected = False
                Key.configure (fg_color = Key.color)

            if Key.isPinned:
                Key.isPinned = False
                Key.configure (fg_color = Key.color) 
            if Key.PinnedBy != None:
                Key.PinnedBy = None
                Key.configure (fg_color = Key.color) 

            if Key.isAttacked:
                Key.isAttacked = False
                Key.configure (fg_color = Key.color) 
            
            if Key.isCastle:
                Key.isCastle = False
            
            if self.Check:
                self.Check = False
            
            if Key.CheckingSlot:
                Key.CheckingSlot = False



# Moving the Piece visually and moving of residents in code                
    def move_piece(self):
        Prev_Key = self.Board_Dictionary.get(self.Previous_ButtonPress)
        Curr_Key = self.Board_Dictionary.get(self.Current_ButtonPress)
     
        Curr_Key.resident = Prev_Key.resident # Prev key passes on the resident

        Prev_Key.resident = None # None since it just transfered to current Key

        Curr_Key.isfresh = False # Both Keys have been messed with so they are not fresh
        Prev_Key.isfresh = False

        Curr_Key.ismarker = False # To avoid clearing from clear_move that removes unused markers

        # Castling logic ( After King moves the rook gets moved too )
        if Curr_Key.isCastle:
            if self.Current_ButtonPress == "C1":
                side_r = "A1"
                rook_m = "D1"
            elif self.Current_ButtonPress == "C8":
                side_r = "A8"
                rook_m = "D8"
            elif self.Current_ButtonPress == "G1":
                side_r = "H1"
                rook_m = "F1"
            elif self.Current_ButtonPress == "G8":
                side_r = "H8"
                rook_m = "F8"
                
            Side_Rook = self.Board_Dictionary.get(side_r)
            Rook_Castle_Move = self.Board_Dictionary.get(rook_m)
            
            Rook_Castle_Move.resident = Side_Rook.resident

            Side_Rook.resident = None


        # Promotion Logic after you move the pawn
        if Curr_Key.resident == 'w_pawn' and self.Current_ButtonPress in self.WhitePromotionTiles or Curr_Key.resident == 'b_pawn' and self.Current_ButtonPress in self.BlackPromotionTiles :
            main.generate_promotion_tab()
            return
        
        self.Post_Move()


    def Post_Move(self):
        self.Transfer_Move_Turn()
        self.Soft_Reset()
        if self.Check: 
            self.Move_Maker('King_Check') # Checks for Checkmate on the event of check ( Simulates all possible moves that pieces may do in the event of check )
        else: 
            self.Move_Maker('Normal') # Checks for Stalemate
        if not self.Valid_Moves: # If empty despite of being in check or no check
            main.Generate_Announcement_Tab() # Initiates the end message
            return
        self.Soft_Reset()



# Helpers
    def Transfer_Move_Turn (self):
        if main.Current_Player == 'White': # Transfering of Players turn after a successful move
            main.Current_Player = 'Black'
        else:
            main.Current_Player = 'White'
    
    def Soft_Reset(self):
        self.clear_move() # Clearing the markers that were not chosen
        self.clear_logic_states() # Deletes the illegal move states
        self.Move_Maker("Threat_Check")  # If White move, reads the black moves (Vice Versa). Upon move of piece, it deletes the logic states because : 1) The white piece does not need them anymore and 2) It allows for real time analysis of illegal moves, (if its no longer attacked, no longer pinned, protected, etc)


if __name__ == "__main__":
    logic = Logic()
    settings_class = Settings()
    main = Main()
    img = Images()
    main.start_menu()
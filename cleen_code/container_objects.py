class Grid:
    def __init__(self, items):
        self.items = items

    def __contains__(self, value):
        print("__contains__ called!")
        return value in self.items

grid = Grid([1, 2, 3])
a = 2
b=19

#print(a in grid)
#print(b in grid)



class Coordinate:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"({self.x}, {self.y})"


# --- Define the Boundaries class ---
class Boundaries:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def __contains__(self, coord):
        """Check if a coordinate is inside the grid limits"""
        return 0 <= coord.x < self.width and 0 <= coord.y < self.height


# --- Define the Grid class ---
class Grid:
    def __init__(self, width, height):
        self.boundaries = Boundaries(width, height)
        self.cells = {}

    def __setitem__(self, coord, value):
        """Allow grid[coord] = value syntax"""
        self.cells[(coord.x, coord.y)] = value

    def __getitem__(self, coord):
        """Allow accessing grid[coord]"""
        return self.cells.get((coord.x, coord.y), None)

    def __contains__(self, coord):
        """Allow 'if coord in grid' syntax by delegating to Boundaries"""
        return coord in self.boundaries

    def mark(self, coord):
        """Mark a coordinate if it's inside the grid"""
        if coord in self:   # internally calls self.__contains__(coord)
            self[coord] = "MARKED"
            print(f"{coord} marked successfully!")
        else:
            print(f"{coord} is out of bounds and cannot be marked.")




# Create a 5x5 grid
#grid = Grid(width=5, height=5)

# Create some coordinates``
#a = Coordinate(2, 3)
#b = Coordinate(6, 1)

# Check if they're inside the grid
#print(a in grid)  # ✅ True
#print(b in grid)  # ❌ False

# Try marking them
#grid.mark(a)  # should mark successfully
#grid.mark(b)  # should say it's out of bounds

# Check stored data
#print(grid.cells)
#print(grid[b])

class DynamicAtributes:

    def __init__(self,attribute):
        
        self.attribute=attribute

    def __getattr__(self,attr):
        if attr.startswith('fallback_'):
            name=attr.replace('fallback_',"")
            return f'[fallback resolved]{name}'
        raise AttributeError(

            f'{self.__class__.__name__} has no attribute {attr}'
        )
    
    def __getattribute__(self, name):
        print(f"Accessing: {name}")
        return super().__getattribute__(name)

dyn=DynamicAtributes('mahdi')
print(dyn.attribute)
print(dyn.fallback_)
dyn.__dict__['name']='ali'
print(dyn.name)
#### wrapped object
class Wrapper:
    def __init__(self, obj):
        self._obj = obj  # wrapped object

    def __getattr__(self, name):
        print(f"Accessing attribute {name!r}")
        return getattr(self._obj, name)

class Person:
    def __init__(self, name):
        self.name = name

p = Person("Alice")
w = Wrapper(p)
print(w.name)
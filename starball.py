"""starball.py
COPY OF Pinball except useing starball(ball) class
Gavin Broderick
CS152A
uses Zelle’s graphicsPlus library to create an interactive starball game in which a ball is launched at a random angle 
bounces off walls, a paddle, and blocks following a collision, 
 and keeps a real-time score display. 

HOW TO RUN 
USE the python starball.py prompt to run in terminal
"""


from graphicsPlus import GraphWin, Point, Rectangle, Circle, Polygon, Text, color_rgb
import random
import math

class Ball:
    """
    Represents a moving ball in the starball simulation.
    
    Attributes:
        center (Point): The current center position of the ball.
        radius (int): Radius of the ball.
        color (str): Fill color of the outer ball.
        dx (float): Horizontal velocity.
        dy (float): Vertical velocity.
        vis (list): List of graphical objects that make up the ball visualization.
    """
    def __init__(self, center, radius, color):
        """
        Initialize a new Ball with specified position, size, and color.
        
        Args:
            center (Point): Initial center position of the ball.
            radius (int): Radius of the ball in pixels.
            color (str): Fill color of the outer ball.
        """
        self.center = center
        self.radius = radius
        self.color = color
        self.dx = 0.0
        self.dy = 0.0

        self.outer = Circle(center, radius)
        self.outer.setFill(color)
        self.outer.setOutline(color_rgb(50, 50, 50))

        self.inner = Circle(center, radius//2)
        self.inner.setFill("white")

        self.vis = [self.outer, self.inner]

    def draw(self, win):
        """
        Draw the ball's visual representation on the window.
        
        Args:
            win (GraphWin): The window to draw the ball on.
        """
        for item in self.vis:
            item.draw(win)

    def move(self, dx, dy):
        """
        Move the ball by the specified displacement.
        
        Args:
            dx (float): Horizontal displacement.
            dy (float): Vertical displacement.
        """
        for item in self.vis:
            item.move(dx, dy)
        self.center.x += dx
        self.center.y += dy

    def update(self, dt):
        """
        Update the ball's position based on its velocity and time step.
        
        Args:
            dt (float): Time step for simulation.
        """
        self.move(self.dx * dt, self.dy * dt)

    def check_walls(self, win):
        """
        Check for collisions with the window boundaries and bounce if needed.
        
        Args:
            win (GraphWin): The window containing the ball.
        """
        x, y = self.center.x, self.center.y
        if x - self.radius < 0 or x + self.radius > win.width:
            self.dx *= -1
        if y - self.radius < 0:
            self.dy *= -1

    def is_out(self, win):
        """
        Check if the ball has fallen below the window boundary.
        
        Args:
            win (GraphWin): The window containing the ball.
            
        Returns:
            bool: True if the ball is below the window boundary, False otherwise.
        """
        return self.center.y - self.radius > win.height

    def launch(self):
        """
        Launch the ball with random initial velocity.
        The horizontal velocity is random, and the vertical velocity is upward.
        """
        self.dx = random.uniform(-3, 3)
        self.dy = -random.uniform(3, 5)

    def stop(self):
        """
        Stop the ball's movement by setting velocity to zero.
        """
        self.dx = self.dy = 0
class StarBall(Ball):
    def __init__(self, center, radius, color):
        super().__init__(center, radius, color)
        # remove the default circles
        for item in self.vis:
            item.undraw()
        self.vis.clear()

        '''build a 5-point star polygon'''
        pts = []
        for i in range(10):
            angle = math.radians(i * 36)            # 360/10
            r = radius if i % 2 == 0 else radius*0.4
            pts.append(Point(center.x + r*math.cos(angle),
                             center.y + r*math.sin(angle)))
        star = Polygon(pts)
        star.setFill(color)
        star.setOutline(color_rgb(50,50,50))
        self.vis.append(star)
class StarBall(Ball):
    """
    A specialized Ball class that displays as a star-shaped polygon instead of a circle.
    Inherits all behavior from the Ball class but changes the visual representation.
    
    Attributes:
        Inherits all attributes from Ball class.
    """
    def __init__(self, center, radius, color):
        """
        Initialize a new StarBall with specified position, size, and color.
        
        Args:
            center (Point): Initial center position of the star ball.
            radius (int): Radius (distance from center to points) of the star.
            color (str): Fill color of the star.
        """
        super().__init__(center, radius, color)
        # remove the default circles
        for item in self.vis:
            item.undraw()
        self.vis.clear()

        # build a 5-point star polygon
        pts = []
        for i in range(10):
            angle = math.radians(i * 36)
            r = radius if i % 2 == 0 else radius*0.4
            pts.append(Point(center.x + r*math.cos(angle),
                             center.y + r*math.sin(angle)))
        star = Polygon(pts)
        star.setFill(color)
        star.setOutline(color_rgb(50,50,50))
        self.vis.append(star)

class Paddle:
    """
    Represents the player-controlled paddle in the starball game.
    
    Attributes:
        width (float): Width of the paddle.
        height (float): Height of the paddle.
        center (Point): Center position of the paddle.
        rect (Rectangle): GraphicsPlus Rectangle object representing the paddle.
    """
    def __init__(self, center, width=80, height=10):
        """
        Initialize a new Paddle at the specified position with given dimensions.
        
        Args:
            center (Point): Center position of the paddle.
            width (float, optional): Width of the paddle. Defaults to 80.
            height (float, optional): Height of the paddle. Defaults to 10.
        """
        self.width = width
        self.height = height
        self.center = center
        self.rect = Rectangle(
            Point(center.x - width/2, center.y - height/2),
            Point(center.x + width/2, center.y + height/2)
        )
        self.rect.setFill("lightblue")
        self.rect.setOutline("black")

    def draw(self, win):
        """
        Draw the paddle on the window.
        
        Args:
            win (GraphWin): The window to draw the paddle on.
        """
        self.rect.draw(win)

    def move(self, dx, win):
        """
        Move the paddle horizontally, ensuring it stays within window bounds.
        
        Args:
            dx (float): Horizontal displacement.
            win (GraphWin): The window containing the paddle.
        """
        if (self.center.x - self.width/2 + dx >= 0 and 
            self.center.x + self.width/2 + dx <= win.width):
            self.rect.move(dx, 0)
            self.center.x += dx

    def check_collision(self, ball):
        """
        Check if the ball has collided with the paddle.
        
        Args:
            ball (Ball): The ball to check for collision.
            
        Returns:
            bool: True if collision detected, False otherwise.
        """
        bx, by = ball.center.x, ball.center.y
        px1 = self.center.x - self.width/2
        px2 = self.center.x + self.width/2
        py1 = self.center.y - self.height/2

        if px1 <= bx <= px2 and py1 <= by + ball.radius <= self.center.y:
            return True
        return False

class Obstacle:
    """
    Base class for obstacles in the starball game.
    This is an abstract class that defines the interface for all obstacle types.
    
    Attributes:
        Various attributes are defined in subclasses.
    """
    def draw(self, win):
        """
        Draw the obstacle on the window.
        
        Args:
            win (GraphWin): The window to draw the obstacle on.
            
        Raises:
            NotImplementedError: This method must be implemented by subclasses.
        """
        raise NotImplementedError("This method should be overridden.")
    
    def check_collision(self, ball):
        """
        Check if the ball has collided with this obstacle and determine collision type.
        
        Args:
            ball (Ball): The ball to check for collision.
            
        Returns:
            str or None: Type of collision ("vertical", "horizontal"), True for handled collision,
                        or None if no collision occurred.
                        
        Raises:
            NotImplementedError: This method must be implemented by subclasses.
        """
        return None

class Block(Obstacle):
    """
    Represents a rectangular obstacle in the starball game.
    
    Attributes:
        rect (Rectangle): GraphicsPlus Rectangle object for the block.
        p1 (Point): First corner point of the rectangle.
        p2 (Point): Second corner point of the rectangle.
    """
    def __init__(self, p1, p2, color):
        """
        Initialize a new Block obstacle.
        
        Args:
            p1 (Point): First corner point of the rectangle.
            p2 (Point): Second corner point of the rectangle.
            color (str): Fill color of the block.
        """
        self.rect = Rectangle(p1, p2)
        self.rect.setFill(color)
        self.rect.setOutline("black")
        self.p1 = p1
        self.p2 = p2

    def draw(self, win):
        """
        Draw the block on the window.
        
        Args:
            win (GraphWin): The window to draw the block on.
        """
        self.rect.draw(win)

    def check_collision(self, ball):
        """
        Check if the ball has collided with this block and determine collision type.
        
        Args:
            ball (Ball): The ball to check for collision.
            
        Returns:
            str or None: "vertical" for side collision, "horizontal" for top/bottom collision,
                        or None if no collision occurred.
        """
        bx, by = ball.center.x, ball.center.y
        min_x = min(self.p1.x, self.p2.x)
        max_x = max(self.p1.x, self.p2.x)
        min_y = min(self.p1.y, self.p2.y)
        max_y = max(self.p1.y, self.p2.y)

        if not (min_x - ball.radius <= bx <= max_x + ball.radius and
                min_y - ball.radius <= by <= max_y + ball.radius):
            return None

        # Determine impact direction
        left = abs(bx - min_x)
        right = abs(bx - max_x)
        top = abs(by - min_y)
        bottom = abs(by - max_y)
        min_dist = min(left, right, top, bottom)

        if min_dist in (left, right):
            return "vertical"  # Hit side wall
        else:
            return "horizontal"  # Hit top/bottom

class CircleBlock(Obstacle):
    """
    Represents a circular obstacle in the starball game.
    
    Attributes:
        center (Point): Center position of the circle.
        radius (float): Radius of the circle.
        circle (Circle): GraphicsPlus Circle object for the obstacle.
    """
    def __init__(self, center, radius, color):
        """
        Initialize a new CircleBlock obstacle.
        
        Args:
            center (Point): Center position of the circle.
            radius (float): Radius of the circle.
            color (str): Fill color of the circle.
        """
        self.center = center
        self.radius = radius
        self.circle = Circle(center, radius)
        self.circle.setFill(color)
        self.circle.setOutline("black")

    def draw(self, win):
        """
        Draw the circle on the window.
        
        Args:
            win (GraphWin): The window to draw the circle on.
        """
        self.circle.draw(win)

    def check_collision(self, ball):
        """
        Check if the ball has collided with this circle and handle the physics.
        Uses proper physical reflection of velocity based on the collision normal.
        
        Args:
            ball (Ball): The ball to check for collision.
            
        Returns:
            bool or None: True if collision occurred and was handled, None otherwise.
        """
        dx = ball.center.x - self.center.x
        dy = ball.center.y - self.center.y
        distance = (dx**2 + dy**2)**0.5

        if distance <= self.radius + ball.radius:
            # Compute normalized normal vector
            nx, ny = dx / distance, dy / distance
            # Reflect velocity: v' = v - 2(v·n)n
            dot = ball.dx * nx + ball.dy * ny
            ball.dx -= 2 * dot * nx
            ball.dy -= 2 * dot * ny
            return True

        return None

class TriangleBlock(Obstacle):
    """
    Represents a triangular obstacle in the starball game.
    
    Attributes:
        center (Point): Center position of the triangle.
        size (float): Size (base) of the triangle.
        vertices (list): List of Point objects for the three vertices.
        triangle (Polygon): GraphicsPlus Polygon object for the triangle.
    """
    def __init__(self, center, size, color):
        """
        Initialize a new TriangleBlock obstacle.
        
        Args:
            center (Point): Center position of the triangle.
            size (float): Size (base) of the triangle.
            color (str): Fill color of the triangle.
        """
        self.center = center
        self.size = size
        x, y = center.x, center.y
        half = size / 2
        height = size * (3**0.5) / 2

        self.vertices = [
            Point(x, y - height / 2),  # Top
            Point(x - half, y + height / 2),  # Bottom left
            Point(x + half, y + height / 2)   # Bottom right
        ]
        self.triangle = Polygon(self.vertices)
        self.triangle.setFill(color)
        self.triangle.setOutline("black")

    def draw(self, win):
        """
        Draw the triangle on the window.
        
        Args:
            win (GraphWin): The window to draw the triangle on.
        """
        self.triangle.draw(win)

    def check_collision(self, ball):
        """
        Check if the ball has collided with this triangle and determine collision type.
        Uses a bounding box approximation with some additional logic for triangle shape.
        
        Args:
            ball (Ball): The ball to check for collision.
            
        Returns:
            str or None: "vertical" for side collision, "horizontal" for top/bottom collision,
                        or None if no collision occurred.
        """
        # Use bounding box approximation for collision detection
        min_x = min(p.x for p in self.vertices)
        max_x = max(p.x for p in self.vertices)
        min_y = min(p.y for p in self.vertices)
        max_y = max(p.y for p in self.vertices)

        bx = ball.center.x
        by = ball.center.y
        
        if not (min_x - ball.radius <= bx <= max_x + ball.radius and
                min_y - ball.radius <= by <= max_y + ball.radius):
            return None
            
        # For a triangle, we'll use a simplified approach:
        # More vertical collision if hits sides, horizontal if hits top or bottom
        if abs(by - min_y) < ball.radius or abs(by - max_y) < ball.radius:
            return "horizontal"
        else:
            return "vertical"

def create_obstacles(win):
    """
    Create a collection of random obstacles for the starball game.
    
    This function generates a random assortment of blocks, circles, and triangles
    with random positions, sizes, and colors in the upper half of the game window.
    
    Args:
        win (GraphWin): The window where obstacles will be placed.
        
    Returns:
        list: A list of Obstacle objects (Block, CircleBlock, TriangleBlock).
    """
    obstacles = []
    
    # Create a mix of different obstacle types
    for _ in range(8):
        x = random.randint(60, win.width - 60)
        y = random.randint(60, win.height//2)
        shape_type = random.choice(["block", "circle", "triangle"])
        color = color_rgb(random.randint(100,255), random.randint(100,255), random.randint(100,255))
        
        if shape_type == "block":
            size = random.randint(30, 50)
            obstacles.append(Block(Point(x, y), Point(x + size, y + size), color))
        elif shape_type == "circle":
            radius = random.randint(15, 30)
            obstacles.append(CircleBlock(Point(x, y), radius, color))
        elif shape_type == "triangle":
            size = random.randint(30, 50)
            obstacles.append(TriangleBlock(Point(x, y), size, color))
            
    return obstacles

def main():
    '''Complies our functions,background and scoring'''
    win = GraphWin("Pinball with StarBall", 600, 500, autoflush=False)
    win.setBackground("gray")

    score = 0
    score_display = Text(Point(80, 20), f"Score: {score}")
    score_display.setFill("white")
    score_display.setSize(14)
    score_display.draw(win)

    ball = StarBall(Point(win.width/2, win.height - 60), 12, "yellow")
    ball.draw(win)


    paddle = Paddle(Point(win.width/2, win.height - 30))
    paddle.draw(win)

    obstacles = create_obstacles(win)
    for o in obstacles:
        o.draw(win)

    dt = 0.02
    launched = False
    frame = 0

    while True:
        if frame % 10 == 0:
            win.update()

        key = win.checkKey()
        if key == "q":
            break
        elif key == "Left":
            paddle.move(-15, win)
        elif key == "Right":
            paddle.move(15, win)
        elif key == "space" and (not launched or ball.is_out(win)):
            ball.move(win.width/2 - ball.center.x, win.height - 60 - ball.center.y)
            ball.launch()
            launched = True
            
            # Reset score when launching a new ball
            if ball.is_out(win):
                score = 0
                score_display.setText(f"Score: {score}")

        if launched:
            ball.update(dt)
            ball.check_walls(win)

            for o in obstacles:
                result = o.check_collision(ball)
                if result == "vertical":
                    ball.dx *= -1
                    score += 10
                    break
                elif result == "horizontal":
                    ball.dy *= -1
                    score += 10
                    break
                elif result is True:  # For CircleBlock which handles its own physics
                    score += 10
                    break

            if paddle.check_collision(ball):
                ball.dy *= -1
                # Add slight angle based on where the ball hits the paddle
                offset = (ball.center.x - paddle.center.x) / (paddle.width/2)
                ball.dx += offset * 2  # Adjust horizontal velocity based on hit position

            score_display.setText(f"Score: {score}")

            if ball.is_out(win):
                ball.stop()
                launched = False

        frame += 1

    win.close()

if __name__ == "__main__":
    '''Final CALL'''
    main()
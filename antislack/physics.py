"""
Core 2D Rigid-Body, Spring, and Coulomb Repulsion Physics Engine
Zero external dependencies — pure Python math for 60fps desktop chaos.
"""

import math
from dataclasses import dataclass


@dataclass
class Body2D:
    x: float
    y: float
    vx: float = 0.0
    vy: float = 0.0
    damping: float = 0.92
    restitution: float = 0.90

    def apply_coulomb_repulsion(
        self,
        cursor_x: float,
        cursor_y: float,
        strength: float = 140000.0,
        radius: float = 280.0,
        dt: float = 1.0 / 60.0,
    ) -> float:
        """Apply inverse-square magnetic repulsion away from the user's mouse cursor.
        Returns current distance to cursor.
        """
        dx = self.x - cursor_x
        dy = self.y - cursor_y
        dist_sq = dx * dx + dy * dy
        dist = math.sqrt(dist_sq) + 1e-4

        if dist < radius:
            # Inverse-square Coulomb force F = k / (r^2 + eps)
            force = strength / (dist_sq + 450.0)
            self.vx += (dx / dist) * force * dt * 60.0
            self.vy += (dy / dist) * force * dt * 60.0

        return dist

    def apply_attraction(
        self,
        target_x: float,
        target_y: float,
        accel: float = 0.85,
        max_speed: float = 14.0,
    ) -> float:
        """Steer toward target (used by angry Word/Thesis documents chasing the mouse!)."""
        dx = target_x - self.x
        dy = target_y - self.y
        dist = math.hypot(dx, dy) + 1e-4
        self.vx += (dx / dist) * accel
        self.vy += (dy / dist) * accel
        spd = math.hypot(self.vx, self.vy)
        if spd > max_speed:
            self.vx = (self.vx / spd) * max_speed
            self.vy = (self.vy / spd) * max_speed
        return dist

    def step_and_bounce(self, min_x: float, min_y: float, max_x: float, max_y: float) -> bool:
        """Integrate velocity and bounce elastically off screen or window boundaries."""
        bounced = False
        self.vx *= self.damping
        self.vy *= self.damping
        self.x += self.vx
        self.y += self.vy

        if self.x < min_x:
            self.x = min_x
            self.vx = abs(self.vx) * self.restitution + 4.5
            bounced = True
        elif self.x > max_x:
            self.x = max_x
            self.vx = -abs(self.vx) * self.restitution - 4.5
            bounced = True

        if self.y < min_y:
            self.y = min_y
            self.vy = abs(self.vy) * self.restitution + 4.5
            bounced = True
        elif self.y > max_y:
            self.y = max_y
            self.vy = -abs(self.vy) * self.restitution - 4.5
            bounced = True

        return bounced

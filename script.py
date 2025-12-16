import math

def perpendicular_offset_points(points, d, side="left"):
    """
    Given a list of coordinates, compute points at a perpendicular distance d
    from the midpoint of each segment, on one consistent side ("left" or "right").
    
    Parameters
    ----------
    points : list of tuples [(x1, y1), (x2, y2), ...]
        The polyline coordinates.
    d : float
        Distance from each segment.
    side : str, optional ("left" or "right")
        Which side of the line to place points, relative to direction A -> B.

    Returns
    -------
    offset_points : list of tuples [(x, y), ...]
        Offset point coordinates.
    """

    offset_points = []

    for i in range(len(points) - 1):
        x1, y1 = points[i]
        x2, y2 = points[i + 1]

        # Midpoint of the segment
        xm = (x1 + x2) / 2
        ym = (y1 + y2) / 2

        # Direction vector and its length
        vx = x2 - x1
        vy = y2 - y1
        length = math.sqrt(vx**2 + vy**2)

        if length == 0:
            continue  # Skip zero-length segments

        # Unit perpendicular vector
        nx = -vy / length
        ny = vx / length

        # Flip for "right" side
        if side.lower() == "right":
            nx *= -1
            ny *= -1

        # Offset point
        xp = xm + d * nx
        yp = ym + d * ny

        offset_points.append((xp, yp))

    return np.array(offset_points)

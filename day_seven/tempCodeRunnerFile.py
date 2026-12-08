        new_shovel_map = find_similiar_points(hat_map)

        for point, map_directions in dict(new_shovel_map).items():
            for map_direction in map_directions:
                hat_map[point].add(map_direction)

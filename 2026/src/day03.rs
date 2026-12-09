use std::collections::HashSet;

use crate::map;
use crate::map::Coordinates;
use crate::map::MapFunctions;


fn square_coords(top_left_rc: &Coordinates, square_length: u8, rotation: u8) -> HashSet<Coordinates> {
    let max_length: u8 = square_length - 1 - rotation;
    HashSet::from([
        *top_left_rc,
        *top_left_rc + Coordinates { row: rotation as i16, col: max_length as i16 },
        *top_left_rc + Coordinates { row: max_length as i16, col: -1 * rotation as i16 },
        *top_left_rc + Coordinates { row: max_length as i16 + rotation as i16, col: max_length as i16 - rotation as i16 },
    ])
}

pub fn solve(data_filepath: &str, part: usize) {
    let map = map::read(data_filepath);
    let tree_coords = map.coords_with_symbol('#');

    let mut ans: u16 = 0;
    let with_rotation = part == 2;

    for square_length in (2..=map.width).rev() {
        // how many squares can start within a row
        // e.g. if map.width = 5 and square_length = 4,
        // - [part 1] only 2 squares of this side length are possible in a given row
        // - [part 2] with rotation, more squares may be possible
        let n_possibilities = if with_rotation {
            map.width - 1
        } else {
            map.width - square_length + 1
        };

        let start_coords = tree_coords.iter()
            .filter(|coord| coord.row < n_possibilities as i16)
            .filter(|coord| coord.col < n_possibilities as i16)
            .collect::<Vec<&Coordinates>>();

        for top_left in start_coords {
            let max_rotation = if with_rotation { square_length - 2 } else { 0 };
            for rotation in 0..=max_rotation {
                let sq_coords = square_coords(&top_left, square_length, rotation);
                ans += sq_coords.is_subset(&tree_coords) as u16;
            }
        }
    }

    if with_rotation {
        assert_eq!(ans, 2544);
    } else {
        assert_eq!(ans, 418);
    }
}

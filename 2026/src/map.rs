use std::fs;
use std::collections::HashSet;
use std::ops::Add;

#[derive(Debug, Copy, Clone, Eq, PartialEq, Hash)]
pub struct Coordinates {
    pub row: i16,
    pub col: i16
}

impl Add for Coordinates {
    type Output = Coordinates;

    fn add(self, other: Coordinates) -> Coordinates {
        Coordinates {
            row: &self.row + other.row,
            col: &self.col + other.col,
        }
    }
}

pub trait MapFunctions {
    fn coords_with_symbol(&self, symbol: char) -> HashSet<Coordinates>;
    fn print(&self);
    fn contains(&self, coord: &Coordinates) -> bool;
}

#[derive(Debug)]
pub struct Map {
    data: Vec<Vec<char>>,

    pub height: u8,
    pub width: u8,
}

impl MapFunctions for Map {
    fn coords_with_symbol(&self, symbol: char) -> HashSet<Coordinates> {
        let mut coords: HashSet<Coordinates> = HashSet::new();
        for (r, row) in self.data.iter().enumerate() {
            for (c, &cell) in row.iter().enumerate() {
                if cell == symbol {
                    coords.insert(Coordinates {
                        row: r as i16,
                        col: c as i16,
                    });
                }
            }
        }
        coords
    }

    fn print(&self) {
        for row in &self.data {
            println!("{}", row.iter().collect::<String>());
        }
    }

    fn contains(&self, coord: &Coordinates) -> bool {
        0 <= coord.row && coord.row < self.height as i16 && 0 <= coord.col && coord.col < self.width as i16
    }
}

pub fn read(filepath: &str) -> Map {
    let contents: String = fs::read_to_string(filepath).expect("Could not read {filepath}");

    let map_data: Vec<Vec<char>> = contents.lines()
        .map(|line| line.chars().collect::<Vec<char>>())
        .collect::<Vec<Vec<char>>>()
    ;
    let map_height: u8 = map_data.len() as u8;
    let map_width: u8 = map_data[0].len() as u8;

    Map { data: map_data, height: map_height, width: map_width }
}

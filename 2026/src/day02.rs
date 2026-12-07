use std::fs;
use phf::phf_map;


const DISTANCE_TO_NEXT_R: phf::Map<char, u8> = phf_map! {
    'r' => 6,
    'o' => 5,
    'y' => 4,
    'g' => 3,
    'b' => 2,
    'v' => 1,
};

const DISTANCE_FROM_PREV_R: phf::Map<char, u8> = phf_map! {
    'r' => 6,
    'o' => 1,
    'y' => 2,
    'g' => 3,
    'b' => 4,
    'v' => 5,
};

fn distance(prev: char, curr: char) -> u8 {
    let mut distance = DISTANCE_TO_NEXT_R.get(&prev).unwrap() + DISTANCE_FROM_PREV_R.get(&curr).unwrap();
    distance = distance % 6;
    if distance == 0 {
        distance = 6;
    }
    distance
}

fn cumulative_distance(route: &[char]) -> u16 {
    let mut prev = 'r';
    let mut total_distance: u16 = 0;
    for curr in route {
        let dist = distance(prev, *curr);
        total_distance += u16::from(dist);
        prev = *curr;
    }
    total_distance
}

fn optimise_route(route: &[char]) -> Vec<char> {
    let mut optimised = route.to_vec();
    optimised.sort_by_key(|&c| DISTANCE_FROM_PREV_R.get(&c).unwrap());
    optimised.reverse();
    optimised
}


pub fn solve(data_filepath: &str, part: usize) {
    let contents: String = fs::read_to_string(data_filepath).unwrap().trim().to_string();
    let contents = contents.chars().collect::<Vec<char>>();
    
    if part == 1 {
        let total_distance = cumulative_distance(&contents);
        assert_eq!(total_distance, 3225);
    } else {
        let new_route = optimise_route(&contents);
        let total_distance = cumulative_distance(&new_route);
        assert_eq!(total_distance, 5455);
    }
}

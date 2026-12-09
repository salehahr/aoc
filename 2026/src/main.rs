use std::env;

mod helpers;
mod map;
mod day03;

fn main() {
    let args: Vec<String> = env::args().collect();
    let day: &str = &args[1];
    let part: usize = args[2].parse().unwrap();
    
    let data_filepath: String = helpers::build_filepath(&day);
    day03::solve(&data_filepath, part);
}

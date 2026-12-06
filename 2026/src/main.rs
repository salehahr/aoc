use std::env;

mod helpers;
mod day01;

fn main() {
    let args: Vec<String> = env::args().collect();
    let day: &str = &args[1];
    let part: usize = args[2].parse().unwrap();
    
    let data_filepath: String = helpers::build_filepath(&day);
    let ans = day01::solve(&data_filepath, part);
}

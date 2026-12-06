use std::fs;

pub fn build_filepath(filename: &str) -> String {
    let ext: &str = ".txt";
    let data_filepath: String = String::from("data/") + &filename + &ext;
    println!("Reading data from {data_filepath}...");
    data_filepath
}

pub fn read_numbers(filepath: &str) -> Vec<i32> {
    let contents: String = fs::read_to_string(filepath).expect("Could not read {data_filepath)");
    let contents: Vec<i32> = contents.trim()
                .split("\n")
                .map(|s| s.trim())
                .filter(|s| !s.is_empty())
                .map(|s| s.parse().unwrap())
                .collect::<Vec<i32>>();
    contents
}


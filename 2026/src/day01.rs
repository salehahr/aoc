use std::collections::HashMap;

use crate::helpers;

fn most_common(freq_map: &HashMap<i32, u8>, n_items: usize) -> i32{
    let mut values: Vec<_> = freq_map.values().collect();
    values.sort();
    values.reverse();

    let top_freqs = &values[..n_items];
    let min_frequency = &top_freqs.iter().min().unwrap();

    let mut ans = 1;
    for (number, freq) in freq_map {
        if freq >= min_frequency {
            ans = ans * number;
        }
    }

    ans
}

fn least_common(freq_map: &HashMap<i32, u8>, n_items: usize) -> i32{
    let mut values: Vec<_> = freq_map.values().collect();
    values.sort();

    let top_freqs = &values[..n_items];
    let max_frequency = &top_freqs.iter().max().unwrap();

    let mut ans = 1;
    for (number, freq) in freq_map {
        if freq <= max_frequency {
            ans = ans * number;
        }
    }

    ans
}

pub fn solve(data_filepath: &str, part: usize) {
    let contents: Vec<i32> = helpers::read_numbers(data_filepath);

    let mut freq_map: HashMap<i32, u8> = HashMap::new();
    for item in contents {
        freq_map.entry(item)
            .and_modify(|i| *i += 1)
            .or_insert(1);
    }

    let n_items = 3;
    if part == 1 {
        let ans = most_common(&freq_map, n_items);
        assert_eq!(ans, 99912526);
    } else {
        let ans = least_common(&freq_map, n_items);
        assert_eq!(ans, 544753692);
    }
}

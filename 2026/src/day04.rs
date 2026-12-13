use crate::helpers;

use std::iter::zip;
use std::collections::HashSet;

fn match_strings(s1: &String, s2: &String) -> bool {
    for (a, b) in zip(s1.chars(), s2.chars()) {
        if a == b || a == '?' || b == '?' {
            continue;
        } else {
            return false;
        }
    }
    true
}

fn is_smallest_instruction(barcode: &String, comb: &str, unique_chars: &HashSet<char>) -> bool {
    if comb.chars().last().unwrap() == '?' {
        let combs_without_wildcard = &unique_chars.iter()
            .map(|ch| comb[..comb.len()-1].to_string() + &ch.to_string())
            .filter(|c| is_smallest_instruction(&barcode, &c, &unique_chars))
            .collect::<Vec<String>>();
        !combs_without_wildcard.is_empty()
    }
    else {
        let mul = barcode.len() as f32 / comb.len() as f32;
        let rep_comb = comb.repeat(mul.ceil() as usize);
        match_strings(&rep_comb, barcode)
    }
}

pub fn solve(data_filepath: &str, part: usize) {
    let data = if part == 1 {
        helpers::read_lines(data_filepath)
    } else {
        vec!(helpers::read_string(data_filepath).replace("\n", ""))
    };

    let mut ans = 0;

    for barcode in data {
        let unique_chars: HashSet<char> = HashSet::from_iter(barcode.replace("?", "").chars());
        if unique_chars.is_empty() || unique_chars.len() == 1 {
            ans += 1;
            continue;
        }

        for (pos, _) in barcode.chars().enumerate() {
            let comb: &str = &barcode[..pos+1];

            if is_smallest_instruction(&barcode, comb, &unique_chars) {
                ans += comb.len();
                break;
            }
        }

    }

    if part == 1 {
        assert_eq!(ans, 8144)
    } else {
        assert_eq!(ans, 1932)
    }
}

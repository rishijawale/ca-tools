# 28 strength-three arrays by partial doubling of affine families

AI tools used: yes

Rushikesh Jawale (Independent researcher), with OpenAI Codex and ChatGPT assistance. The results extend the 32 proposed bounds in [issue #519](https://github.com/chrispbsmolen/ca-tools/issues/519) and use the established Chateauneuf–Kreher partial-doubling recipe described by [Dohyeon Kim](https://github.com/chrispbsmolen/ca-tools/blob/a69e849b189ca7b1b1d25ebf9ed9e2aa7c239810/submissions/kimdohyeon-t3-partial-doubling-2026-12/HOW.md). No new construction method, priority over competing submissions, or optimality is claimed. The submitted certificates and resulting arrays are licensed under CC BY 4.0; all ingredient authors and inherited method references are preserved.

The [original audit](https://github.com/rishijawale/ca-tools/blob/01b51428d7df5df010358354d904cfefecf17c3a/jawale-partial-audit/affine.csv) records the family and pair hashes. The base arrays come from [Arhan Canli’s verified affine families](https://doi.org/10.5281/zenodo.23839216). Each JSON certificate names the **expanded array** SHA-256 of the table's verified strength-three row and the canonical SHA-256 of the stored verified strength-two pair array, rather than the hash of the family file. The pair sources are credited below; `builds_on` includes the inherited method IDs. The 28 strict improvements were checked against the table, derived entries and frame at commit `ef36a5f1ce383854c826ed2f06c3baf5a22094bb`; the four surpassed proposals (v=8 at k=43720 and 16462, v=16 at k=82974 and 21822) are excluded. Maintainer review determines the final priority and table entry.

## Ingredients and sizes

| v | k | N | Previous best at comparison | Affine family A (in table/certificates) | Pair B (in table/arrays) | d |
|---:|---:|---:|---:|---|---|---:|
| 4 | 90,728 | 1,021 | 1,024 | `CPHF_16_90723_4_3.txt` (Arhan Canli) | `CA_19_2_6_4.txt` (Meagher and Stevens 2005) | 5 |
| 4 | 90,727 | 1,012 | 1,024 | `CPHF_16_90723_4_3.txt` (Arhan Canli) | `CA_16_2_5_4.txt` (Aaron Dwyer CA_Database via CAs::dwyerCA; Bose orthogonal array method (1938)) | 4 |
| 4 | 49,768 | 961 | 964 | `CPHF_15_49763_4_3.txt` (Arhan Canli) | `CA_19_2_6_4.txt` (Meagher and Stevens 2005) | 5 |
| 4 | 49,767 | 952 | 964 | `CPHF_15_49763_4_3.txt` (Arhan Canli) | `CA_16_2_5_4.txt` (Aaron Dwyer CA_Database via CAs::dwyerCA; Bose orthogonal array method (1938)) | 4 |
| 4 | 15,184 | 841 | 844 | `CPHF_13_15179_4_3.txt` (Arhan Canli) | `CA_19_2_6_4.txt` (Meagher and Stevens 2005) | 5 |
| 4 | 15,183 | 832 | 844 | `CPHF_13_15179_4_3.txt` (Arhan Canli) | `CA_16_2_5_4.txt` (Aaron Dwyer CA_Database via CAs::dwyerCA; Bose orthogonal array method (1938)) | 4 |
| 5 | 75,085 | 1,681 | 1,685 | `CPHF_13_75079_5_3.txt` (Arhan Canli) | `CA_29_2_7_5.txt` (Colbourn, Martirosyan, Mullen, Shasha, Sherwood and Yucas 2006) | 6 |
| 5 | 75,084 | 1,665 | 1,685 | `CPHF_13_75079_5_3.txt` (Arhan Canli) | `CA_25_2_6_5.txt` (Aaron Dwyer CA_Database via CAs::dwyerCA; Bose orthogonal array method (1938)) | 5 |
| 5 | 36,554 | 1,561 | 1,565 | `CPHF_12_36548_5_3.txt` (Arhan Canli) | `CA_29_2_7_5.txt` (Colbourn, Martirosyan, Mullen, Shasha, Sherwood and Yucas 2006) | 6 |
| 5 | 36,553 | 1,545 | 1,565 | `CPHF_12_36548_5_3.txt` (Arhan Canli) | `CA_25_2_6_5.txt` (Aaron Dwyer CA_Database via CAs::dwyerCA; Bose orthogonal array method (1938)) | 5 |
| 5 | 17,879 | 1,441 | 1,445 | `CPHF_11_17873_5_3.txt` (Arhan Canli) | `CA_29_2_7_5.txt` (Colbourn, Martirosyan, Mullen, Shasha, Sherwood and Yucas 2006) | 6 |
| 5 | 17,878 | 1,425 | 1,445 | `CPHF_11_17873_5_3.txt` (Arhan Canli) | `CA_25_2_6_5.txt` (Aaron Dwyer CA_Database via CAs::dwyerCA; Bose orthogonal array method (1938)) | 5 |
| 7 | 55,589 | 3,697 | 3,703 | `CPHF_10_55581_7_3.txt` (Arhan Canli) | `CA_55_2_9_7.txt` (Lkhagvajargal Batzorig) | 8 |
| 7 | 55,588 | 3,661 | 3,703 | `CPHF_10_55581_7_3.txt` (Arhan Canli) | `CA_49_2_8_7.txt` (Aaron Dwyer CA_Database via CAs::dwyerCA; Bose orthogonal array method (1938)) | 7 |
| 7 | 22,542 | 3,361 | 3,367 | `CPHF_9_22534_7_3.txt` (Arhan Canli) | `CA_55_2_9_7.txt` (Lkhagvajargal Batzorig) | 8 |
| 7 | 22,541 | 3,325 | 3,367 | `CPHF_9_22534_7_3.txt` (Arhan Canli) | `CA_49_2_8_7.txt` (Aaron Dwyer CA_Database via CAs::dwyerCA; Bose orthogonal array method (1938)) | 7 |
| 9 | 77,657 | 7,137 | 7,209 | `CPHF_9_77648_9_3.txt` (Arhan Canli) | `CA_81_2_10_9.txt` (Aaron Dwyer CA_Database via CAs::dwyerCA; Bose orthogonal array method (1938)) | 9 |
| 9 | 27,347 | 6,417 | 6,489 | `CPHF_8_27338_9_3.txt` (Arhan Canli) | `CA_81_2_10_9.txt` (Aaron Dwyer CA_Database via CAs::dwyerCA; Bose orthogonal array method (1938)) | 9 |
| 9 | 10,009 | 5,697 | 5,769 | `CPHF_7_10000_9_3.txt` (Arhan Canli) | `CA_81_2_10_9.txt` (Aaron Dwyer CA_Database via CAs::dwyerCA; Bose orthogonal array method (1938)) | 9 |
| 11 | 64,014 | 11,781 | 11,891 | `CPHF_8_64003_11_3.txt` (Arhan Canli) | `CA_121_2_12_11.txt` (Christopher Smolen) | 11 |
| 11 | 20,736 | 10,461 | 10,571 | `CPHF_7_20725_11_3.txt` (Arhan Canli) | `CA_121_2_12_11.txt` (Christopher Smolen) | 11 |
| 13 | 38,428 | 17,329 | 17,485 | `CPHF_7_38415_13_3.txt` (Arhan Canli) | `CA_169_2_14_13.txt` (Christopher Smolen) | 13 |
| 13 | 11,301 | 15,145 | 15,301 | `CPHF_6_11288_13_3.txt` (Arhan Canli) | `CA_169_2_14_13.txt` (Christopher Smolen) | 13 |
| 17 | 26,618 | 34,017 | 34,289 | `CPHF_6_26601_17_3.txt` (Arhan Canli) | `CA_289_2_18_17.txt` (Christopher Smolen) | 17 |
| 19 | 37,457 | 47,557 | 47,899 | `CPHF_6_37438_19_3.txt` (Arhan Canli) | `CA_361_2_20_19.txt` (Christopher Smolen) | 19 |
| 23 | 64,326 | 84,525 | 85,031 | `CPHF_6_64303_23_3.txt` (Arhan Canli) | `CA_529_2_24_23.txt` (Christopher Smolen) | 23 |
| 23 | 13,894 | 72,381 | 72,887 | `CPHF_5_13871_23_3.txt` (Arhan Canli) | `CA_529_2_24_23.txt` (Christopher Smolen) | 23 |
| 25 | 84,314 | 108,625 | 109,225 | `CPHF_6_84289_25_3.txt` (Arhan Canli) | `CA_625_2_26_25.txt` (Christopher Smolen) | 25 |

## Reproduction

The certificates follow [the upstream ckpart-1 format](https://github.com/chrispbsmolen/ca-tools/blob/ef36a5f1ce383854c826ed2f06c3baf5a22094bb/tools/CONSTRUCTION_CERT.md#ckpart-1-partial-doubling-at-strength-3-since-2026-12-31). Take every row of A and append the first d entries. Then for each s=1,...,v−1, take each B row in order, write its first d entries, repeat its (d+1)st entry to fill the remaining h−d original columns, and append the first d entries shifted by s modulo v. This is the deterministic order specified by ckpart-1, without random choices. The output has h+d columns and N_A+(v−1)N_B rows. Rows are decimal integers separated by single spaces, each terminated by LF.

For a triple without twins, A covers it. For a pair of twins with equal target values, A covers the pair and third value. For unequal values, choose the nonzero shift equal to their difference and use pair coverage in B, subtracting the shift from the third target when it lies in another copied column. The hypotheses and canonical hashes are checked by the upstream certificate verifier.

From the root of a current upstream checkout with a C compiler and Python 3:

```sh
python3 tools/check_constructions.py submissions/jawale-2027-01-ckpart-certificates --light
```

The verifier checks the family and pair hashes, expands each verified affine family as a stream, compares its canonical hash to the input array hash, and rebuilds the output hash without the need to store the many-gigabyte expansions. The upstream table workflow determines acceptance.

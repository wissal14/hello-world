# References

`master/master_v1_original.jpg`: the master reference as supplied, 720x1600.
SHA-256 `a92a37f4cd24421ed69afa6684db834507571de7093816ebe6f252e74970d69c`
`master/master_v1_clean.png`: the same frame cropped to the area without app buttons
(x 0-630, y 46-610 of the original). Use this one as a style input for image tools.

Both files are ignored by git because the repository is public and the frame is another
creator's work showing other people's account details. A new cloud session will therefore not
have them. If they are missing, ask the owner to attach the image again and check it with
`sha256sum` (an app may re-compress it; then compare by eye).

Once the repository is private and the owner agrees, remove the two image lines from `.gitignore`
and commit the files.

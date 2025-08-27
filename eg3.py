## String

student = "logesh"

print(student.upper())
print(student.capitalize())

## practice example :

mobile = "9944667788"
masked = mobile[:2] +" ****** " + mobile[-2:]
print(masked)

## String formating :

song = "agar tum sathukoo"
artist = "logesh"
format = f"{song.title()}-{artist.title()}"

print(format)


## Replacement :

location = "Rasipuram"
fixed = location.replace("Rasipuram","Chennai")

print(fixed)

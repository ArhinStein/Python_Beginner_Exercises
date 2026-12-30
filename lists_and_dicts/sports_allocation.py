#Creating a map with names of people and their sports of interest
Sports_Allocation = {
    'Ralp Williams' :'Football',
    'Michael Tippett':'Basketball',
    'Edward Elgar':'Baseball',
    'Rebecca Clarke':'Netball',
    'Ethel Smyth':'Badminton',
    'Frank Bridge':'Rugby'
    }

for name, sport in Sports_Allocation.items():
    print(name + ': ' + sport)
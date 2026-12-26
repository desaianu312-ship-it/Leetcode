select id,movie,description,rating
from Cinema
where description !='boring' And id % 2!=0
order by rating DESC
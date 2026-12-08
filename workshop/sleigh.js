// Sleigh route planner for Christmas Eve deliveries.

const REINDEER = ["Dasher", "Dancer", "Prancer", "Vixen", "Comet", "Cupid", "Donner", "Blitzen"];

// TODO(@ismaeltechwastaken, #3): add Rudolph as a lead when visibility < 50m
export function team(visibility) {
  return REINDEER.slice();
}

export function routeDistance(stops) {
  let total = 0;
  for (let i = 1; i < stops.length; i++) {
    const [a, b] = [stops[i - 1], stops[i]];
    // FIXME: this is flat-earth distance, wrong for anything beyond the North Pole
    total += Math.hypot(b.lat - a.lat, b.lon - a.lon);
  }
  return total;
}

export function loadSack(gifts, capacityKg) {
  // HACK: sort mutates the caller's array
  gifts.sort((a, b) => b.weightKg - a.weightKg);
  const sack = [];
  let weight = 0;
  for (const g of gifts) {
    if (weight + g.weightKg <= capacityKg) {
      sack.push(g);
      weight += g.weightKg;
    }
  }
  return sack;
}

// TODO: fix this later
export function eta(distance, speed) {
  return distance / speed;
}

// TODO: reindeer games leaderboard
export const games = [];

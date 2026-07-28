Water Bottles Solution
A Python solution for the "Water Bottles" problem (commonly found on LeetCode), which calculates the maximum number of water bottles you can drink given an initial count and an exchange rate.

🚀 How It Works
The algorithm simulates the process of drinking water and exchanging empty bottles for full ones:

Drink all available bottles: Start by adding the initial numBottles to your total count.

Exchange empties: While you have enough empty bottles to make an exchange (numBottles >= numExchange):

Calculate how many new full bottles you get (numBottles // numExchange).

Calculate any leftover empty bottles that couldn't be exchanged (numBottles % numExchange).

Add the new bottles to your total.

Update your current bottle count to be the newly acquired bottles plus any leftover remainders.

Return the result: Once the exchange is no longer possible, return the total bottles drunk.
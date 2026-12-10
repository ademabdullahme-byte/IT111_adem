
const assignedScore = function(score) {
    if (score >= 95){
        return "You earned a A.";}
    else if (score >= 85){
        return "You earned a B";}
    else if (score >= 75){
        return "You earned a C";}
    else if (score >= 65){
        return "You earned a D";}
    else (score >= 50);{
        return "You have an F";}
};
alert(assignedScore(88));
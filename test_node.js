const fs = require('fs');

fetch('http://localhost:8000/api/accounts/debug/')
  .then(res => res.json())
  .then(data => {
    fs.writeFileSync('/Users/arafathabir/Code/Daffodil Help Desk/debug_node.json', JSON.stringify(data, null, 2));
    console.log("Wrote debug data to disk.");
  })
  .catch(err => {
    fs.writeFileSync('/Users/arafathabir/Code/Daffodil Help Desk/debug_node.json', JSON.stringify({error: err.toString()}));
  });

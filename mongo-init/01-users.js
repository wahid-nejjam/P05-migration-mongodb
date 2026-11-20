const base = db.getSiblingDB("migration_nosql");

const comptes = [
  {
    nom: "migration_app",
    variable: "MONGODB_PASSWORD",
    role: "readWrite"
  },
  {
    nom: "lecture_app",
    variable: "MONGODB_READ_PASSWORD",
    role: "read"
  }
];

for (const compte of comptes) {
  if (!process.env[compte.variable]) {
    throw new Error("Variable requise : " + compte.variable);
  }
}

for (const compte of comptes) {
  base.createUser({
    user: compte.nom,
    pwd: process.env[compte.variable],
    roles: [
      { role: compte.role, db: "migration_nosql" }
    ]
  });
}

print("Comptes applicatifs créés.");

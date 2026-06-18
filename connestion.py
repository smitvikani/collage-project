import psycopg2

con = psycopg2.connect(
   "postgresql://neondb_owner:npg_4PRW0ZHBNXuy@ep-young-sunset-adm820k3-pooler.c-2.us-east-1.aws.neon.tech/collage_management?sslmode=require&channel_binding=require"
)

cursor = con.cursor()

print("Connected Successfully")
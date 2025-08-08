up:
	cd ./docker-compose && docker compose -f kafka.yml up -d

down:
	cd ./docker-compose && docker compose -f kafka.yml down --remove-orphans

create-initial-topics:
	kafka-topics --create --bootstrap-server localhost:9092 --replication-factor 1 --partitions 1 --topic orders
	kafka-topics --create --bootstrap-server localhost:9092 --replication-factor 1 --partitions 1 --topic added-buns
	kafka-topics --create --bootstrap-server localhost:9092 --replication-factor 1 --partitions 1 --topic added-beef-patty
	kafka-topics --create --bootstrap-server localhost:9092 --replication-factor 1 --partitions 1 --topic added-tomato
	kafka-topics --create --bootstrap-server localhost:9092 --replication-factor 1 --partitions 1 --topic added-cheese
	kafka-topics --create --bootstrap-server localhost:9092 --replication-factor 1 --partitions 1 --topic finished-orders

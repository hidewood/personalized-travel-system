from utils.database import db

class Vertex(db.Model):
    """
    Vertex model - represents a node in the path graph
    """
    __tablename__ = 'vertexes'
    __table_args__ = {'extend_existing': True}

    vertex_id = db.Column(db.Integer, primary_key=True)
    label = db.Column(db.String(255), nullable=True)
    x = db.Column(db.Integer, nullable=False)
    y = db.Column(db.Integer, nullable=False)
    type = db.Column(db.Integer, nullable=False)

    def to_dict(self):
        """Convert vertex to dictionary"""
        return {
            'vertex_id': self.vertex_id,
            'label': self.label,
            'x': self.x,
            'y': self.y,
            'type': self.type
        }

class Edge(db.Model):
    """
    Edge model - represents a connection between two vertices
    """
    __tablename__ = 'edges'
    __table_args__ = {'extend_existing': True}

    edge_id = db.Column(db.Integer, primary_key=True)
    src_id = db.Column(db.Integer, db.ForeignKey('vertexes.vertex_id'), nullable=True)
    dest_id = db.Column(db.Integer, db.ForeignKey('vertexes.vertex_id'), nullable=True)
    weight = db.Column(db.Integer, nullable=True)
    crowding = db.Column(db.Float, default=1.0, nullable=True)
    is_rideable = db.Column(db.Boolean, default=True, nullable=True)

    # Define relationships
    source = db.relationship('Vertex', foreign_keys=[src_id], backref='outgoing_edges')
    destination = db.relationship('Vertex', foreign_keys=[dest_id], backref='incoming_edges')

    def get_time_weight(self):
        """Calculate time-based weight considering crowding"""
        return int(self.weight / self.crowding)

    def get_rideable_weight(self):
        """Calculate weight for rideable transportation"""
        if not self.is_rideable:
            return self.get_time_weight()
        else:
            return int(self.get_time_weight() / 3)

    def get_weight_by_strategy(self, strategy):
        """
        Get weight based on strategy:
        0 - shortest distance
        1 - shortest time (considering crowding)
        2 - rideable transportation
        """
        if strategy == 0:
            return self.weight
        elif strategy == 1:
            return self.get_time_weight()
        elif strategy == 2:
            return self.get_rideable_weight()
        else:
            return self.weight  # Default to distance

    def to_dict(self):
        """Convert edge to dictionary"""
        return {
            'edge_id': self.edge_id,
            'src_id': self.src_id,
            'dest_id': self.dest_id,
            'weight': self.weight,
            'crowding': self.crowding,
            'is_rideable': self.is_rideable
        }
